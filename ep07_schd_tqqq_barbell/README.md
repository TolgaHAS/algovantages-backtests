# Episode 07: 90% SCHD + 10% TQQQ vs. 100% VOO (15-Year Barbell Backtest)

Quantitative backtest by **Tolga Has** ([tolgahas.com](https://tolgahas.com)) across `3,809` real trading days (`2011-10-20`–`2026-12-14`) using split-adjusted prices and actual cash dividends (`yfinance auto_adjust=False, actions=True`), paired with a transparent `2000–2011` (`2,969` trading days) synthetic pre-inception stress test (`IVE` + `DVY` + daily-reset `3x QQQ` with `^IRX` financing).

## Video & Written Study
- **Full Video Breakdown (YouTube):** [I Backtested 90% SCHD + 10% TQQQ vs. VOO (15-Year Math)](https://youtu.be/6q4U7Z-HFTc) *(Scheduled `2026-12-17` · `20:00 TSİ`)*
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

## Quickstart
```bash
pip install yfinance pandas numpy
python schd_tqqq_barbell_backtest.py
```

*Disclaimer: Educational & quantitative research only. Not financial advice.*
