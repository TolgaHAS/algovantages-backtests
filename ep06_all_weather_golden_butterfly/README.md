# Episode 06: 60/40 vs. All-Weather vs. Golden Butterfly (22-Year Multi-Asset Backtest)

Quantitative backtest by **Tolga Has** ([tolgahas.com](https://tolgahas.com)) across `5,546` aligned trading days (`2004-11-18`–`2026-12-04`) using dividend-adjusted `yfinance` daily prices (`SPY, VBR, TLT, SHY, GLD` + `IJS, IEF, DBC` sensitivity checks).

## Video & Written Study
- **Full Video Breakdown (YouTube):** [I Backtested Dalio's All-Weather vs. Golden Butterfly (SPY, VBR, TLT, GLD) — 2022 Broke the Myth](https://youtu.be/7m3BJB_qaKw)
- **Written Research Brief (EN):** [tolgahas.com — 60/40 vs. All-Weather vs. Golden Butterfly (`22-Year Backtest`)](https://tolgahas.com/en/projects/algovantages/all-weather-vs-golden-butterfly/)
- **Written Research Brief (TR):** [tolgahas.com — 60/40 vs. All-Weather vs. Golden Butterfly (`22 Yıllık Backtest`)](https://tolgahas.com/projeler/algovantages/all-weather-vs-golden-butterfly/)

## Summary (`$10,000` Initial Capital, Annual January Rebalance)

| Portfolio | Final Value | CAGR | Volatility | Sharpe | MaxDD | Ulcer |
| :--- | ---: | ---: | ---: | :---: | ---: | :---: |
| 100% S&P 500 (SPY) | $91,527.44 | 10.57% | 18.87% | 0.42 | -55.19% | 12.23 |
| Classic 60/40 (SPY/TLT) | $56,362.14 | 8.16% | 10.54% | 0.42 | -28.43% | 7.14 |
| Golden Butterfly (VBR) | $50,534.66 | 7.63% | 8.59% | 0.43 | -19.94% | 4.40 |
| Permanent Portfolio (25x4) | $44,284.86 | 6.98% | 7.43% | 0.41 | -18.36% | 4.16 |
| All-Weather (SPY/TLT/SHY/GLD) | $42,622.60 | 6.80% | 7.73% | 0.37 | -23.20% | 5.34 |

## Quickstart
```bash
pip install yfinance pandas numpy
python all_weather_golden_butterfly_backtest.py
```

*Disclaimer: Educational & quantitative research only. Not financial advice.*
