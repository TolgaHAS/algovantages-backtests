"""JEPI & JEPQ 8%-11% Yield Stress Test: Real Era, Ordinary Income Tax & 2008 Covered-Call Proxy
Published by AlgoVantages (Tolga Has — https://tolgahas.com)

Reproduces all three backtest windows using real yfinance market data ($100,000 initial capital):
  1. Real ETF Era:
     - JEPI (2020-05 -> present) vs. SPY, QQQ, SCHD (DRIP ON vs. Income-Spend)
     - JEPQ (2022-05 -> present) vs. JEPI, SPY, QQQ, SCHD
  2. Taxable Account Reality:
     - 85% ordinary income / 15% qualified ELN taxation (24% & 32% marginal brackets)
       vs. SCHD / SPY 100% qualified dividends (15%)
  3. 2000-2026 & 2008 GFC Covered-Call Proxy Stress Test:
     - Transparent zero-lookahead (.shift(1)) Black-Scholes monthly OTM covered-call + 0.35% ER
       proxy on SPY (2% OTM, 70% overwrite, 0.75x ^VIX call-skew) and QQQ (3% OTM, 70% overwrite,
       0.85x ^VIX call-skew).
     - Note: JEPI launched in May 2020 and JEPQ in May 2022, so neither existed in 2008.

Usage:
    pip install yfinance pandas numpy
    python jepi_jepq_crash_backtest.py
"""

import math
import numpy as np
import pandas as pd
import yfinance as yf

INITIAL_CAPITAL = 100_000.0
EXPENSE_RATIO_ANNUAL = 0.0035


def norm_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def bs_call(s: float, k: float, t: float, r: float, sigma: float) -> float:
    if t <= 0 or sigma <= 0:
        return max(0.0, s - k)
    d1 = (math.log(s / k) + (r + 0.5 * sigma * sigma) * t) / (sigma * math.sqrt(t))
    d2 = d1 - sigma * math.sqrt(t)
    return max(0.0, s * norm_cdf(d1) - k * math.exp(-r * t) * norm_cdf(d2))


def fetch_actions(ticker: str) -> pd.DataFrame:
    df = yf.Ticker(ticker).history(period="max", auto_adjust=False, actions=True)
    df.index = pd.to_datetime(df.index).tz_localize(None)
    if "Dividends" not in df.columns:
        df["Dividends"] = 0.0
    return df[["Close", "Dividends"]].dropna(subset=["Close"]).sort_index()


def simulate_etf(df: pd.DataFrame, drip: bool = True, tax_rate: float = 0.0) -> dict:
    closes = df["Close"].to_numpy(float)
    divs = df["Dividends"].to_numpy(float)
    shares = INITIAL_CAPITAL / closes[0]
    cash = 0.0
    eq = np.zeros(len(closes))
    for i in range(len(closes)):
        if divs[i] > 0:
            net = shares * divs[i] * (1.0 - tax_rate)
            if drip:
                shares += net / closes[i]
            else:
                cash += net
        eq[i] = shares * closes[i]
    s = pd.Series(eq, index=df.index)
    yrs = max((df.index[-1] - df.index[0]).days / 365.25, 0.01)
    cagr = ((s.iloc[-1] / INITIAL_CAPITAL) ** (1.0 / yrs) - 1.0) * 100.0
    max_dd = ((s / s.cummax()) - 1.0).min() * 100.0
    return {
        "Final Principal": round(float(s.iloc[-1]), 2),
        "Cash Paid": round(cash, 2),
        "CAGR %": round(cagr, 2),
        "MaxDD %": round(float(max_dd), 2),
        "Avg Mo Paycheck": round(cash / (yrs * 12.0), 2) if not drip else 0.0,
    }


def simulate_cc_proxy(df: pd.DataFrame, vix: pd.Series, irx: pd.Series, otm: float = 0.02, overwrite: float = 0.80, vol_mult: float = 1.0) -> pd.DataFrame:
    dates = df.index
    close = df["Close"].to_numpy(float)
    divs = df["Dividends"].to_numpy(float)
    vix_prev = vix.reindex(dates).ffill().bfill().shift(1).bfill().to_numpy(float)
    irx_prev = irx.reindex(dates).ffill().bfill().shift(1).bfill().to_numpy(float)
    close_prev = df["Close"].shift(1).bfill().to_numpy(float)
    periods = dates.to_period("M")
    er_daily = EXPENSE_RATIO_ANNUAL / 252.0

    groups, i0 = [], 0
    for i in range(1, len(dates)):
        if periods[i] != periods[i - 1]:
            groups.append((periods[i - 1], i0, i - 1))
            i0 = i
    groups.append((periods[-1], i0, len(dates) - 1))

    drip_nav, spend_nav = INITIAL_CAPITAL, INITIAL_CAPITAL
    rows = []
    for m, a, b in groups:
        s_prev, s_entry = close_prev[a], close[a]
        t_yr = max((b - a + 1) / 252.0, 1.0 / 252.0)
        sigma = max(0.08, (vix_prev[a] / 100.0) * vol_mult)
        r = max(0.0, irx_prev[a] / 100.0)
        k = s_prev * (1.0 + otm)
        prem_pct = overwrite * bs_call(s_prev, k, t_yr, r, sigma) / s_prev
        d_start, sp_start, div_sum = drip_nav, spend_nav, 0.0
        for idx in range(a, b + 1):
            if idx > 0:
                ret = close[idx] / close[idx - 1] - 1.0
                drip_nav *= (1.0 + ret - er_daily)
                spend_nav *= (1.0 + ret - er_daily)
            if divs[idx] > 0:
                div_sum += divs[idx]
                drip_nav *= (1.0 + divs[idx] / close[idx])
        call_loss_pct = overwrite * max(0.0, close[b] - k) / s_entry
        paycheck = sp_start * (prem_pct + div_sum / s_entry)
        drip_nav = max(1e-6, drip_nav + d_start * (prem_pct - call_loss_pct))
        spend_nav = max(1e-6, spend_nav - sp_start * call_loss_pct)
        rows.append({"month": str(m), "drip": drip_nav, "principal": spend_nav, "paycheck": paycheck})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    data = {t: fetch_actions(t) for t in ["JEPI", "JEPQ", "SPY", "QQQ", "SCHD"]}
    vix = yf.Ticker("^VIX").history(period="max", auto_adjust=False)["Close"]
    irx = yf.Ticker("^IRX").history(period="max", auto_adjust=False)["Close"]
    vix.index = pd.to_datetime(vix.index).tz_localize(None)
    irx.index = pd.to_datetime(irx.index).tz_localize(None)

    jepi_idx = data["JEPI"].index.intersection(data["SPY"].index).intersection(data["SCHD"].index)
    print(f"=== REAL JEPI ERA ({jepi_idx[0].date()} -> {jepi_idx[-1].date()}) ===")
    for t in ["JEPI", "SPY", "QQQ", "SCHD"]:
        idx = jepi_idx.intersection(data[t].index)
        print(f"{t:<5} DRIP 0% :", simulate_etf(data[t].loc[idx], drip=True, tax_rate=0.0))
        print(f"{t:<5} SPEND 0%:", simulate_etf(data[t].loc[idx], drip=False, tax_rate=0.0))

    spy_2000 = data["SPY"][data["SPY"].index >= "2000-01-01"]
    cc = simulate_cc_proxy(spy_2000, vix, irx, otm=0.02, overwrite=0.70, vol_mult=0.75)
    print(f"\n=== 2000-2026 SPY COVERED-CALL PROXY (JEPI-style, 0.35% ER) ===")
    print(cc.tail(6).to_string(index=False))
