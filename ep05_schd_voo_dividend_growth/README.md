# Episode 05: SCHD vs. VOO vs. VIG Dividend Growth, Tax Drag & Snowball Backtest

Quantitative backtest by **Tolga Has** ([tolgahas.com](https://tolgahas.com)) across `3,801` aligned trading days (`2011-10-20`–`2026-12-02`) using `yfinance` (`auto_adjust=False, actions=True`) share-ledger accounting.

## Video & Written Study
- **Full Video Breakdown (YouTube):** [Does Dividend Growth Beat the S&P 500? (SCHD vs. VOO 15-Year Python Backtest)](https://youtu.be/ucNoUdi7HxA)
- **Written Research Brief (EN):** [tolgahas.com — Does Dividend Growth Beat the S&P 500? (`SCHD` vs. `VOO`)](https://tolgahas.com/en/projects/algovantages/schd-vs-voo-dividend-growth/)
- **Written Research Brief (TR):** [tolgahas.com — Temettü Büyümesi S&P 500'ü Yener mi? (`SCHD` vs. `VOO`)](https://tolgahas.com/projeler/algovantages/schd-vs-voo-dividend-growth/)

## Summary (`$10,000` Initial Capital, 0% Tax vs. 15% Qualified Tax)

| Portfolio | 0% Tax Final | CAGR (0%) | 15% Tax Final | Sharpe (0%) | Max Drawdown |
| :--- | ---: | ---: | ---: | :---: | ---: |
| VOO DRIP | $79,384.83 | 14.69% | $76,347.69 | 0.66 | -34.01% |
| 50/50 SCHD+VOO | $75,188.42 | 14.28% | $71,174.65 | 0.68 | -33.51% |
| SCHD DRIP | $68,909.38 | 13.62% | $64,181.42 | 0.65 | -33.37% |
| VIG DRIP | $63,681.16 | 13.03% | $60,914.40 | 0.63 | -31.72% |

## Quickstart
```bash
pip install yfinance pandas numpy
python schd_voo_dividend_backtest.py
```

*Disclaimer: Educational & quantitative research only. Not financial advice.*
