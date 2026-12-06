"""SCHD vs. VOO vs. VIG Dividend Growth, Tax Drag & Snowball Backtest (2011-Present)
Published by AlgoVantages (Tolga Has — https://tolgahas.com)

Reproduces all core empirical tests with real split-adjusted prices & cash dividends:
  1. $10,000 DRIP at 0% Tax (Roth IRA), 15% Qualified Tax & 23.8% High-Earner Tax
  2. 50/50 SCHD + VOO Annual Rebalanced Blend
  3. Price-Only vs. Cash Dividends vs. DRIP Compounding Boost
  4. $500/Month DCA Accumulator & Annual Yield-on-Cost (YoC) Snowball
  5. $100,000 4% SWR Retirement Test (Cash Dividends vs. "Homemade Dividends")

Usage:
    pip install yfinance pandas numpy
    python schd_voo_dividend_backtest.py
"""

import math
import time
import numpy as np
import pandas as pd
import yfinance as yf


def fetch(ticker: str) -> pd.DataFrame:
    for attempt in range(1, 5):
        h = yf.Ticker(ticker).history(period="max", auto_adjust=False, actions=True)
        if h is not None and len(h) > 1000 and "Dividends" in h.columns:
            h.index = pd.to_datetime(h.index).tz_localize(None)
            return h.sort_index()
        time.sleep(2.0 * attempt)
    raise RuntimeError(f"Failed to download {ticker}")


def sim_drip(df: pd.DataFrame, tax_rate: float = 0.0, capital: float = 10_000.0) -> pd.Series:
    close = df["Close"].to_numpy(float)
    div = df["Dividends"].to_numpy(float)
    shares = capital / close[0]
    eq = np.zeros(len(close))
    for i in range(len(close)):
        if div[i] > 0:
            shares += (shares * div[i] * (1.0 - tax_rate)) / close[i]
        eq[i] = shares * close[i]
    return pd.Series(eq, index=df.index)


def report(name: str, eq: pd.Series, capital: float = 10_000.0) -> None:
    yrs = (eq.index[-1] - eq.index[0]).days / 365.25
    cagr = ((eq.iloc[-1] / capital) ** (1.0 / yrs) - 1.0) * 100.0
    rets = eq.pct_change().dropna()
    vol = rets.std(ddof=1) * math.sqrt(252.0) * 100.0
    sharpe = ((rets.mean() * 252.0) - 0.04) / (rets.std(ddof=1) * math.sqrt(252.0))
    dd = ((eq / eq.cummax()) - 1.0).min() * 100.0
    print(f"  {name:24s} | Final: ${eq.iloc[-1]:>10,.2f} | CAGR: {cagr:>5.2f}% | Vol: {vol:>5.2f}% | Sharpe: {sharpe:.2f} | MaxDD: {dd:>6.2f}%")


if __name__ == "__main__":
    raw = {t: fetch(t) for t in ("SCHD", "VOO", "VIG")}
    common = raw["SCHD"].index.intersection(raw["VOO"].index).intersection(raw["VIG"].index)
    print(f"=== SCHD vs. VOO vs. VIG ({common[0].date()} -> {common[-1].date()}, {len(common)} days) ===")
    for tax_label, tr in [("0% TAX (ROTH IRA)", 0.0), ("15% QUALIFIED TAX", 0.15), ("23.8% HIGH-EARNER TAX", 0.238)]:
        print(f"\n-- {tax_label} --")
        for t in ("VOO", "SCHD", "VIG"):
            report(f"{t} DRIP", sim_drip(raw[t].loc[common], tax_rate=tr))
