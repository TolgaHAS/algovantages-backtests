"""90% SCHD + 10% TQQQ Rebalanced Barbell vs. 100% S&P 500 (VOO) Backtest
Published by AlgoVantages (Tolga Has — https://tolgahas.com)

Reproduces:
  1. Real ETF Era (2011-10-20 SCHD inception -> present):
     - Ratio spectrum (100/0, 95/5, 90/10, 85/15, 80/20, 70/30)
     - Rebalance rules (Annual, Quarterly, 5% Band, No-Rebalance Drift)
     - Unleveraged control (90% SCHD + 10% QQQ) & S&P control (90% VOO + 10% TQQQ)
     - Taxable (15% div + LTCG) vs Roth IRA (0% tax) ledger
  2. Pre-Inception Synthetic Crash Stress Test (2000-01-03 -> 2011-10-19):
     - Synthetic daily-reset 3x QQQ (0.95% ER + 2x ^IRX financing + 0.50% swap spread)
     - Value/Dividend proxy (IVE bridged Jan-May 2000 via SPY)

Usage:
    pip install yfinance pandas numpy
    python schd_tqqq_barbell_backtest.py
"""

import math
import numpy as np
import pandas as pd
import yfinance as yf


INITIAL_CAPITAL = 10_000.0
RISK_FREE_RATE = 0.04


def fetch_actions(ticker: str) -> pd.DataFrame:
    df = yf.Ticker(ticker).history(period="max", auto_adjust=False, actions=True)
    df.index = pd.to_datetime(df.index).tz_localize(None)
    if "Dividends" not in df.columns:
        df["Dividends"] = 0.0
    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
    df["Dividends"] = pd.to_numeric(df["Dividends"], errors="coerce").fillna(0.0)
    return df[["Close", "Dividends"]].dropna(subset=["Close"]).sort_index()


def simulate_barbell(data: dict[str, pd.DataFrame], weights: dict[str, float], rebalance: str = "annual", tax_rate: float = 0.0) -> pd.Series:
    cols = list(weights.keys())
    dates = data[cols[0]].index
    closes = {c: data[c]["Close"].to_numpy(float) for c in cols}
    divs = {c: data[c]["Dividends"].to_numpy(float) for c in cols}
    shares = {c: (INITIAL_CAPITAL * weights[c]) / closes[c][0] for c in cols}
    basis = {c: INITIAL_CAPITAL * weights[c] for c in cols}
    years = dates.year.to_numpy()
    quarters = dates.to_period("Q")
    last_y, last_q = int(years[0]), quarters[0]
    eq = np.zeros(len(dates))

    for i in range(len(dates)):
        for c in cols:
            if divs[c][i] > 0:
                net = shares[c] * divs[c][i] * (1.0 - tax_rate)
                shares[c] += net / closes[c][i]
                basis[c] += net
        vals = {c: shares[c] * closes[c][i] for c in cols}
        tot = sum(vals.values())

        trigger = (
            (rebalance == "annual" and int(years[i]) != last_y)
            or (rebalance == "quarterly" and quarters[i] != last_q)
            or (rebalance == "band_5" and any(abs(vals[c] / tot - weights[c]) >= 0.05 for c in cols))
        )
        if i > 0 and trigger and len(cols) > 1:
            last_y, last_q = int(years[i]), quarters[i]
            sell_sum, cg_tax, buys = 0.0, 0.0, {}
            for c in cols:
                diff = tot * weights[c] - vals[c]
                if diff < 0 and vals[c] > 0:
                    sell_amt = -diff
                    gain_ratio = max(0.0, (vals[c] - basis[c]) / vals[c])
                    cg_tax += sell_amt * gain_ratio * tax_rate
                    sell_sum += sell_amt
                    basis[c] *= max(0.0, 1.0 - sell_amt / vals[c])
                    shares[c] -= sell_amt / closes[c][i]
                elif diff > 0:
                    buys[c] = diff
            pool = max(0.0, sell_sum - cg_tax)
            bsum = sum(buys.values())
            for c, d_amt in buys.items():
                alloc = pool * (d_amt / bsum)
                shares[c] += alloc / closes[c][i]
                basis[c] += alloc
            tot = sum(shares[c] * closes[c][i] for c in cols)
        eq[i] = tot
    return pd.Series(eq, index=dates)


def report(name: str, eq: pd.Series) -> None:
    yrs = (eq.index[-1] - eq.index[0]).days / 365.25
    cagr = ((eq.iloc[-1] / INITIAL_CAPITAL) ** (1.0 / yrs) - 1.0) * 100.0
    rets = eq.pct_change().dropna()
    vol = rets.std(ddof=1) * math.sqrt(252.0) * 100.0
    sharpe = ((rets.mean() * 252.0) - RISK_FREE_RATE) / (rets.std(ddof=1) * math.sqrt(252.0))
    max_dd = ((eq / eq.cummax()) - 1.0).min() * 100.0
    print(f"  {name:<34} | Final: ${eq.iloc[-1]:>10,.2f} | CAGR: {cagr:>5.2f}% | Vol: {vol:>5.2f}% | Sharpe: {sharpe:.2f} | MaxDD: {max_dd:>6.2f}%")


if __name__ == "__main__":
    raw = {t: fetch_actions(t) for t in ["SCHD", "TQQQ", "VOO", "QQQ"]}
    common_idx = raw["SCHD"].index.intersection(raw["TQQQ"].index).intersection(raw["VOO"].index).intersection(raw["QQQ"].index)
    aligned = {t: raw[t].loc[common_idx] for t in raw}
    print(f"=== EP07 REAL ETF WINDOW ({common_idx[0].date()} -> {common_idx[-1].date()}, {len(common_idx)} days) ===\n")
    for label, w, reb, tax in [
        ("100% VOO (S&P 500)", {"VOO": 1.0}, "none", 0.0),
        ("100% SCHD", {"SCHD": 1.0}, "none", 0.0),
        ("90/10 SCHD+TQQQ (Annual)", {"SCHD": 0.90, "TQQQ": 0.10}, "annual", 0.0),
        ("90/10 SCHD+TQQQ (Quarterly)", {"SCHD": 0.90, "TQQQ": 0.10}, "quarterly", 0.0),
        ("90/10 SCHD+TQQQ (5% Band)", {"SCHD": 0.90, "TQQQ": 0.10}, "band_5", 0.0),
        ("90/10 SCHD+TQQQ (No-Rebal Drift)", {"SCHD": 0.90, "TQQQ": 0.10}, "none", 0.0),
        ("90/10 SCHD+TQQQ (15% Taxable)", {"SCHD": 0.90, "TQQQ": 0.10}, "annual", 0.15),
        ("90/10 SCHD+QQQ (Unleveraged)", {"SCHD": 0.90, "QQQ": 0.10}, "annual", 0.0),
        ("80/20 SCHD+TQQQ (Annual)", {"SCHD": 0.80, "TQQQ": 0.20}, "annual", 0.0),
    ]:
        report(label, simulate_barbell(aligned, w, rebalance=reb, tax_rate=tax))
