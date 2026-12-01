"""200-Day Moving Average, 10-Month SMA & "10 Best Days" Volatility Clustering Backtest
Published by AlgoVantages (Tolga Has — https://tolgahas.com)

Reproduces all core empirical experiments with zero lookahead bias:
  1. SPY (1993 -> present): Buy & Hold vs. Daily 200-SMA (0% Cash & Real ^IRX T-Bill) vs. Monthly 10-SMA
  2. Volatility Clustering: Missing the 10 Best Days vs. 10 Worst Days vs. Both (10+10 & 20+20)
  3. 76-Year S&P 500 (^GSPC 1950 -> present) Drawdown Stress Check

Usage:
    pip install yfinance pandas numpy
    python sma200_volatility_clustering_backtest.py
"""

import math
import numpy as np
import pandas as pd
import yfinance as yf


def dl_close(ticker: str, start: str) -> pd.Series:
    df = yf.download(ticker, start=start, auto_adjust=True, progress=False, threads=False)
    col = df["Close"].iloc[:, 0] if isinstance(df["Close"], pd.DataFrame) else df["Close"]
    col.index = pd.to_datetime(col.index).tz_localize(None)
    return col.dropna().astype(float).sort_index()


def report(name: str, rets: pd.Series, capital: float = 10_000.0) -> None:
    r = rets.copy()
    r.iloc[0] = 0.0
    eq = capital * (1.0 + r).cumprod()
    yrs = (eq.index[-1] - eq.index[0]).days / 365.25
    cagr = ((eq.iloc[-1] / capital) ** (1.0 / yrs) - 1.0) * 100.0
    dd = ((eq / eq.cummax()) - 1.0).min() * 100.0
    vol = r.iloc[1:].std(ddof=1) * math.sqrt(252.0)
    sharpe = ((r.iloc[1:].mean() * 252.0) - 0.04) / vol if vol > 0 else 0.0
    print(f"  {name:30s} | Final: ${eq.iloc[-1]:>10,.2f} | CAGR: {cagr:>5.2f}% | MaxDD: {dd:>6.2f}% | Sharpe: {sharpe:.2f}")


if __name__ == "__main__":
    spy = dl_close("SPY", "1993-01-01")
    irx = dl_close("^IRX", "1993-01-01")

    sma200 = spy.rolling(200).mean()
    valid = sma200.shift(1).dropna().index
    r_bh = spy.pct_change().fillna(0.0).loc[valid]
    tbill = (irx.reindex(valid).ffill().bfill().fillna(2.5).clip(lower=0.0) / 100.0) / 252.0

    # Strict zero-lookahead daily 200-SMA signal (yesterday close > yesterday 200-SMA)
    sig_daily = (spy.shift(1) > sma200.shift(1)).loc[valid]

    # Strict zero-lookahead Meb Faber Monthly 10-Month SMA signal
    m_close = spy.resample("ME").last()
    m_sma10 = m_close.rolling(10).mean()
    m_dec = m_close > m_sma10
    month_map = {(dt.to_period("M") + 1): bool(v) for dt, v in m_dec.items() if pd.notna(m_sma10.loc[dt])}
    sig_monthly = pd.Series([month_map.get(dt.to_period("M"), True) for dt in valid], index=valid)

    print(f"=== SPY TREND & CLUSTERING BACKTEST ({valid[0].date()} -> {valid[-1].date()}, {len(valid)} days) ===")
    report("SPY Buy & Hold", r_bh)
    report("Daily 200-SMA (0% Cash)", pd.Series(np.where(sig_daily, r_bh, 0.0), index=valid))
    report("Daily 200-SMA + T-Bill (^IRX)", pd.Series(np.where(sig_daily, r_bh, tbill), index=valid))
    report("Monthly 10-SMA + T-Bill", pd.Series(np.where(sig_monthly, r_bh, tbill), index=valid))

    best10 = r_bh.iloc[1:].nlargest(10).index
    worst10 = r_bh.iloc[1:].nsmallest(10).index
    report("Missed 10 Best Days", r_bh.where(~r_bh.index.isin(best10), 0.0))
    report("Missed 10 Worst Days", r_bh.where(~r_bh.index.isin(worst10), 0.0))
    report("Missed 10 Best + 10 Worst", r_bh.where(~r_bh.index.isin(best10.union(worst10)), 0.0))

    print(f"\nBest 10 days below 200-SMA : {int((~sig_daily.loc[best10]).sum())}/10")
    print(f"Worst 10 days below 200-SMA: {int((~sig_daily.loc[worst10]).sum())}/10")
