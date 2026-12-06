"""60/40 vs. All-Weather vs. Golden Butterfly — 22-Year Multi-Asset Backtest (2004-Present)
Published by AlgoVantages (Tolga Has — https://tolgahas.com)

Core 5-ETF Universe (aligned to GLD inception 2004-11-18 -> present):
  - SPY: S&P 500 Large-Cap Equities
  - VBR: Vanguard Small-Cap Value ETF (primary small-cap value pick over IJS)
  - TLT: 20+ Year US Treasury Bonds
  - SHY: 1-3 Year US Treasury Bonds
  - GLD: Physical Gold

Sensitivity Checks:
  - IJS: S&P Small-Cap 600 Value ETF (Golden Butterfly factor-purity check)
  - IEF: 7-10 Year US Treasury Bonds (60/40 & All-Weather intermediate-bond check)

Usage:
    pip install yfinance pandas numpy
    python all_weather_golden_butterfly_backtest.py
"""

import math
import time
import numpy as np
import pandas as pd
import yfinance as yf


TICKERS = ["SPY", "VBR", "TLT", "SHY", "GLD", "IJS", "IEF"]
INITIAL_CAPITAL = 10_000.0
RISK_FREE_RATE = 0.04


def fetch_close(ticker: str) -> pd.Series:
    for attempt in range(1, 5):
        h = yf.Ticker(ticker).history(period="max", auto_adjust=True)
        if h is not None and len(h) > 1000:
            s = h["Close"].dropna().astype(float)
            s.index = pd.to_datetime(s.index).tz_localize(None)
            return s.sort_index()
        time.sleep(1.5 * attempt)
    raise RuntimeError(f"Failed to fetch {ticker}")


def simulate_annual_rebal(prices: pd.DataFrame, weights: dict[str, float]) -> pd.Series:
    cols = list(weights.keys())
    w = np.array([weights[c] for c in cols], dtype=float)
    rets = prices[cols].pct_change().fillna(0.0).to_numpy(float)
    years = prices.index.year.to_numpy()

    cur = INITIAL_CAPITAL * w
    vals = np.zeros(len(prices))
    last_y = int(years[0])
    for i in range(len(prices)):
        if i > 0:
            cur = cur * (1.0 + rets[i])
        if int(years[i]) != last_y:
            cur = cur.sum() * w
            last_y = int(years[i])
        vals[i] = cur.sum()
    return pd.Series(vals, index=prices.index)


def report(name: str, eq: pd.Series) -> None:
    yrs = (eq.index[-1] - eq.index[0]).days / 365.25
    cagr = ((eq.iloc[-1] / INITIAL_CAPITAL) ** (1.0 / yrs) - 1.0) * 100.0
    rets = eq.pct_change().dropna()
    vol = rets.std(ddof=1) * math.sqrt(252.0) * 100.0
    sharpe = ((rets.mean() * 252.0) - RISK_FREE_RATE) / (rets.std(ddof=1) * math.sqrt(252.0))
    dd_pct = ((eq / eq.cummax()) - 1.0) * 100.0
    max_dd = float(dd_pct.min())
    ulcer = float(np.sqrt(np.mean(np.square(dd_pct.to_numpy()))))
    print(
        f"  {name:<30} | Final: ${eq.iloc[-1]:>9,.2f} | CAGR: {cagr:>5.2f}% | "
        f"Vol: {vol:>5.2f}% | Sharpe: {sharpe:.2f} | MaxDD: {max_dd:>6.2f}% | Ulcer: {ulcer:.2f}"
    )


if __name__ == "__main__":
    raw = {t: fetch_close(t) for t in TICKERS}
    prices = pd.concat(raw, axis=1).dropna().sort_index()
    print(
        f"=== EP06: 60/40 vs. All-Weather vs. Golden Butterfly "
        f"({prices.index[0].date()} -> {prices.index[-1].date()}, {len(prices)} days) ===\n"
    )
    portfolios = {
        "100% S&P 500 (SPY)": {"SPY": 1.0},
        "Classic 60/40 (SPY/TLT)": {"SPY": 0.60, "TLT": 0.40},
        "Classic 60/40 (SPY/IEF)": {"SPY": 0.60, "IEF": 0.40},
        "All-Weather (SPY/TLT/SHY/GLD)": {"SPY": 0.30, "TLT": 0.40, "SHY": 0.15, "GLD": 0.15},
        "All-Weather (IEF+GLD Check)": {"SPY": 0.30, "TLT": 0.40, "IEF": 0.15, "GLD": 0.15},
        "Golden Butterfly (VBR)": {"SPY": 0.20, "VBR": 0.20, "TLT": 0.20, "SHY": 0.20, "GLD": 0.20},
        "Golden Butterfly (IJS Check)": {"SPY": 0.20, "IJS": 0.20, "TLT": 0.20, "SHY": 0.20, "GLD": 0.20},
        "Permanent Portfolio (25x4)": {"SPY": 0.25, "TLT": 0.25, "SHY": 0.25, "GLD": 0.25},
    }
    for name, weights in portfolios.items():
        report(name, simulate_annual_rebal(prices, weights))
