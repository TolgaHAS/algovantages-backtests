# Episode 08: JEPI & JEPQ Pay 8%–11% — 2008 Crash & Tax Stress Test

Quantitative backtest by **Tolga Has** ([tolgahas.com](https://tolgahas.com)) across `6,783` real trading days (`2000-01-03`–`2026-12-21`) using split-adjusted prices and actual cash dividends (`yfinance auto_adjust=False, actions=True`), ELN ordinary-income tax modeling (`85%` ordinary / `15%` qualified), and a calibrated zero-lookahead `.shift(1)` Black-Scholes monthly OTM covered-call proxy (`0.35%` annual ER).

> **Methodology Transparency:** `JEPI` launched in **May 2020** (`1,655` trading days) and `JEPQ` launched in **May 2022** (`1,163` trading days) — neither fund existed in 2008. Real ETF windows and the calibrated `2000–2026` covered-call proxy are reported separately so no synthetic data is ever passed off as live fund history.

## Video & Written Study
- **YouTube Channel:** [@AlgoVantages](https://www.youtube.com/@AlgoVantages) *(EP08 video URL will be linked here once scheduled)*
- **Written Research Brief (EN):** [tolgahas.com — JEPI & JEPQ 2008 Crash & Tax Stress Test](https://tolgahas.com/en/projects/algovantages/jepi-jepq-2008-crash-stress-test/)
- **Written Research Brief (TR):** [tolgahas.com — JEPI ve JEPQ 2008 Çöküş & Vergi Stres Testi](https://tolgahas.com/projeler/algovantages/jepi-jepq-2008-crash-stress-test/)

## Summary (`$100,000` Initial Capital)

| Strategy / Window | Final / Trough | CAGR | Sharpe | MaxDD | Monthly Income |
| :--- | ---: | ---: | :---: | ---: | ---: |
| JEPI Real DRIP (`2020–2026`, 0% Tax) | $196,976.35 | 10.84% | 0.64 | -13.72% | Gross $797.90/mo |
| JEPI Real DRIP (`2020–2026`, 24% Bracket · 22.65% Eff.) | $173,732.30 | 8.75% | 0.46 | -14.63% | Net $617.18/mo |
| JEPI Real DRIP (`2020–2026`, 32% Bracket · 29.45% Eff.) | $167,297.91 | 8.13% | 0.41 | -14.94% | Net $562.92/mo |
| SPY Real DRIP (`2020–2026`, 0% Tax) | $272,180.23 | 16.42% | 0.74 | -24.50% | $194.11/mo |
| SCHD Real DRIP (`2020–2026`, 0% Tax) | $256,708.90 | 15.39% | 0.76 | -16.82% | $458.64/mo |
| SCHD Real DRIP (`2020–2026`, 15% Qualified) | $247,770.30 | 14.77% | 0.72 | -17.14% | Net $389.84/mo |
| JEPQ Real DRIP (`2022–2026`, 0% Tax) | $181,374.60 | 13.72% | 0.59 | -20.06% | Gross $946.44/mo |
| JEPQ Real DRIP (`2022–2026`, 32% Bracket · 29.45% Eff.) | $155,871.64 | 10.06% | 0.41 | -20.51% | Net $667.71/mo |
| QQQ Real DRIP (`2022–2026`, 0% Tax) | $211,745.16 | 17.58% | 0.65 | -22.77% | $72.90/mo |

## 2008 GFC Covered-Call Proxy Stress Test (`Oct 2007` Peak, `$100,000` Start)

Call implied volatility calibrated empirically for put-skew (`0.75x ^VIX` SPY 2% OTM / `0.85x ^VIX` QQQ 3% OTM, `70%` overwrite, `0.35%` ER, zero-lookahead `.shift(1)`). Live overlap validation: JEPI `9.57%` vs. `9.72%` avg yield (`0.836` daily corr); JEPQ `11.36%` vs. `12.23%` avg yield (`0.932` daily corr).

| Metric | JEPI-Style SPY Proxy (Spend) | JEPQ-Style QQQ Proxy (Spend) |
| :--- | ---: | ---: |
| Principal Trough | $42,538.12 (`-57.46%`) | $44,163.63 (`-55.84%`) |
| Pre-Crash → Post-Crash Paycheck | $918.67 → $595.23/mo (`-35.21%`) | $967.19 → $612.08/mo (`-36.72%`) |
| Lowest Post-Crash Paycheck (`2011-05`) | $217.80/mo (`-76.29%`) | $211.07/mo (`-78.18%`) |
| 2009–2013 Rebound (vs. Underlying DRIP) | `+53.18%` (vs. SPY `+201.20%`) | `+94.08%` (vs. QQQ `+261.61%`) |
| Principal Recovery | Never recovered (`230.4` mo underwater) | `2015-02-20` (`88.4` mo underwater) |

## Quickstart
```bash
pip install yfinance pandas numpy
python jepi_jepq_crash_backtest.py
```

*Disclaimer: Educational & quantitative research only. Not financial advice.*
