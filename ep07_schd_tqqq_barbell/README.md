# Episode 07: 90% SCHD + 10% TQQQ vs. 100% VOO (15-Year Barbell Backtest)

Quantitative backtest by **Tolga Has** ([tolgahas.com](https://tolgahas.com)) across `3,809` real trading days (`2011-10-20`–`2026-12-14`) using split-adjusted prices and actual cash dividends (`yfinance auto_adjust=False, actions=True`), paired with a transparent `2000–2011` (`2,969` trading days) synthetic pre-inception stress test (`IVE` + `DVY` + daily-reset `3x QQQ` with `^IRX` financing).

## Video & Written Study
- **Full Video Breakdown (YouTube):** [I Backtested 90% SCHD + 10% TQQQ vs. VOO (15-Year Math)](https://youtu.be/6q4U7Z-HFTc)
- **Flagship Short #1 (YouTube Shorts):** [The Hidden Trap in 90% SCHD + 10% TQQQ](https://youtube.com/shorts/zgDHDEJA4rw)
- **Written Research Brief (EN):** [tolgahas.com — 90% SCHD + 10% TQQQ vs. 100% VOO (15-Year Barbell Backtest)](https://tolgahas.com/en/projects/algovantages/schd-tqqq-barbell-backtest/)
- **Written Research Brief (TR):** [tolgahas.com — %90 SCHD + %10 TQQQ vs. %100 VOO (15 Yıllık Barbell Backtesti)](https://tolgahas.com/projeler/algovantages/schd-tqqq-barbell-backtest/)

## Summary (`$10,000` Initial Capital, 0% Tax Baseline Unless Noted)

| Portfolio | Final Value | CAGR | Volatility | Sharpe | MaxDD | Ulcer |
| :--- | ---: | ---: | ---: | :---: | ---: | :---: |
| 100% VOO (S&P 500) | $74,818.81 | 14.21% | 16.80% | 0.64 | -34.01% | 6.12 |
| 100% SCHD | $65,494.66 | 13.21% | 15.36% | 0.63 | -33.37% | 5.02 |
| 90% SCHD + 10% TQQQ (Annual) | $112,043.77 | 17.29% | 18.53% | 0.74 | -37.49% | 6.11 |
| 90% SCHD + 10% TQQQ (No Rebal) | $181,032.86 | 21.06% | 37.39% | 0.59 | -62.98% | 20.01 |
| 90% SCHD + 10% TQQQ (15% Tax) | $96,538.57 | 16.14% | 18.55% | 0.69 | -37.53% | 6.28 |
| 90% SCHD + 10% QQQ (1x Control) | $71,457.63 | 13.86% | 15.32% | 0.67 | -32.54% | 4.89 |

## Rebalance Timing-Luck Check (12 Calendar Months vs. 3 Quarterly Shifts)

Testing the first trading day of every calendar month (`2011-10-20`–`2026-12-14`, `3,809` trading days, `0%` tax) confirms that **January** (`$112,043.77`, `17.29%` CAGR, `0.74` Sharpe) is the #1 timing outlier across all 12 annual start months, while **August** is the lowest (`$98,183.02`, `16.27%` CAGR, `0.69` Sharpe):

| Schedule | Final Value | CAGR | Sharpe | MaxDD |
| :--- | ---: | ---: | :---: | ---: |
| Annual — Jan (Max Outlier) | $112,043.77 | 17.29% | 0.74 | -37.49% |
| Annual — 12-Month Mean | $103,505.40 | 16.67% | 0.71 | — |
| Annual — 12-Month Median | $103,382.88 | 16.67% | 0.71 | — |
| Annual — Aug (Min) | $98,183.02 | 16.27% | 0.69 | -38.46% |
| Quarterly — Jan/Apr/Jul/Oct | $108,631.38 | 17.05% | 0.73 | -37.49% |
| Quarterly — Feb/May/Aug/Nov | $99,781.71 | 16.40% | 0.71 | -37.15% |
| Quarterly — Mar/Jun/Sep/Dec | $101,862.11 | 16.55% | 0.71 | -37.56% |
| Quarterly — 3-Phase Mean | $103,425.07 | 16.67% | 0.72 | — |

Pre-tax **Annual vs. Quarterly is a statistical tie** (`$103.5K` vs. `$103.4K`, `16.67%` CAGR each). However, even the worst calendar month (`Aug`, `$98,183`, `0.69` Sharpe) beat `100% VOO` (`$74,819`, `0.64` Sharpe) by `+$23,364`, and annual rebalancing's structural edge is 4x lower turnover (`15` vs. `60` trades) plus LTCG holding periods in taxable accounts.

## Quickstart
```bash
pip install yfinance pandas numpy
python schd_tqqq_barbell_backtest.py
```

*Disclaimer: Educational & quantitative research only. Not financial advice.*
