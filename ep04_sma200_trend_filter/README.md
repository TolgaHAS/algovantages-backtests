# Episode 04: 200-Day Moving Average, 10-Month SMA & "10 Best Days" Volatility Clustering

Quantitative backtest by **Tolga Has** ([tolgahas.com](https://tolgahas.com)) across `8,314` dividend-adjusted `SPY` days (`1993-11-12`–`2026-11-24`), real `^IRX` T-bill yields, and `19,147` `^GSPC` days back to 1950.

## Video & Written Study
- **Full Video Breakdown (YouTube):** [I Backtested the 200-Day Moving Average Across 76 Years of S&P 500 Crashes (Python Math)](https://youtu.be/-Ra3StPvdk8)
- **YouTube Shorts #1 (`00:47`):** [Wall Street's '10 Best Days' Chart Is Missing Half the Math](https://youtube.com/shorts/OUxR7Kc7qk0)
- **YouTube Shorts #2 (`00:50`):** [How 200-SMA Halved the 2008 Crash Yet Lost $109,018](https://youtube.com/shorts/oBea3Nj5eAA)
- **YouTube Shorts #3 (`00:54`):** [The 1-Line Python Fix That Slashes 200-SMA Whipsaws by 78.6%](https://youtube.com/shorts/VccSa9S4oyY)
- **Written Research Brief (EN):** [tolgahas.com — 200-Day Moving Average & '10 Best Days' Myth](https://tolgahas.com/en/projects/algovantages/200-day-moving-average-volatility-clustering/)
- **Written Research Brief (TR):** [tolgahas.com — 200 Günlük Hareketli Ortalama ve 'En İyi 10 Gün' Efsanesi](https://tolgahas.com/projeler/algovantages/200-day-moving-average-volatility-clustering/)

## Summary (`$10,000` Initial Capital)

| Strategy | Final Value | CAGR | Max Drawdown | Sharpe | Switches |
| :--- | ---: | ---: | ---: | ---: | :---: |
| SPY Buy & Hold | $276,766.71 | 10.58% | -55.19% | 0.42 | `0` |
| Daily 200-SMA (0% Cash) | $143,223.21 | 8.39% | -28.0% | 0.4 | `215` |
| Daily 200-SMA + T-Bill (`^IRX`) | $167,748.31 | 8.91% | -22.6% | 0.44 | `215` |
| Monthly 10-SMA + T-Bill (`^IRX`) | $217,539.97 | 9.77% | -24.08% | 0.48 | `46` |
| Missed 10 Best Days | $120,093.70 | 7.82% | -70.91% | 0.29 | `—` |
| Missed 10 Best + 10 Worst | $287,956.22 | 10.71% | -55.39% | 0.44 | `—` |

## Quickstart
```bash
pip install yfinance pandas numpy
python sma200_volatility_clustering_backtest.py
```

*Disclaimer: Educational & quantitative research only. Not financial advice.*
