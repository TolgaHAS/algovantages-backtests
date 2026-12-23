# AlgoVantages — Open-Source Quantitative Finance Backtests

> *"In a world full of financial noise, we are your signal."*

Official reproducible Python backtests powering the **[AlgoVantages YouTube Channel](https://www.youtube.com/@AlgoVantages)** and quantitative research published by **Tolga Has** ([tolgahas.com](https://tolgahas.com)).

---

## Episodes & Studies

| Episode | Topic | Universe & Window | Key Empirical Finding | Video & Study | Code |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **01** | **Buy the Dip vs. Monthly DCA** | `SPY` (`2000-01-03` – `2026-11-18`, `6,761` bars) | Monthly DCA (`$937,869.94`, `11.26%` XIRR) beat `-10%` Dip (`-$18,704.47`), `-20%` Crash (`-$37,112.07`), and `-10%` Dip + 3% Cash (`-$8,764.52`). | [Full Video](https://youtu.be/tNB4yXVWi1c) · [Shorts](https://youtube.com/shorts/2ENhf9OmnHE) · [Study (EN)](https://tolgahas.com/en/projects/algovantages/buy-the-dip-vs-dca/) · [Study (TR)](https://tolgahas.com/projeler/algovantages/buy-the-dip-vs-dca/) | [`ep01_buy_the_dip/`](./ep01_buy_the_dip) |
| **02** | **Global Markowitz Optimization vs. 60/40** | `SPY, QQQ, TLT, GLD, VNQ` (`2016-11-21` – `2026-11-18`, `2,512` bars) | Max Sharpe Optimal (`54.45% QQQ / 45.55% GLD`) turned `$10,000` into **`$47,143.91`** (`0.83` Sharpe) vs. Classic 60/40 at `$23,137.81` (`0.44` Sharpe). | [Full Video](https://youtu.be/yJAKpqx0kvg) · [Shorts](https://youtube.com/shorts/TQK7paMDOSw) · [Study (EN)](https://tolgahas.com/en/projects/algovantages/markowitz-portfolio-optimization/) · [Study (TR)](https://tolgahas.com/projeler/algovantages/markowitz-portfolio-optimization/) | [`ep02_markowitz_portfolio/`](./ep02_markowitz_portfolio) |
| **03** | **Leveraged ETFs (`TQQQ`) vs. `QQQ` Volatility Decay** | `QQQ, QLD, TQQQ` (`2000-01-03` – `2026-11-23`, `6,764` bars) | `3x TQQQ` hit `$2,392,960.16` post-2010 (`5.57%/yr` drag), trailed `1x QQQ` (`$16,603.92` vs. `$11,657.37`) from Nov 2021 peak, and crashed **`-99.97%`** (`$3.93` trough) across Dot-Com + GFC (`1.03x` full-cycle Kelly). | [Full Video](https://youtu.be/P81Tjn9mXLg) · [Shorts](https://youtube.com/shorts/c1YqfTXVMnQ) · [Study (EN)](https://tolgahas.com/en/projects/algovantages/tqqq-volatility-decay/) · [Study (TR)](https://tolgahas.com/projeler/algovantages/tqqq-volatility-decay/) | [`ep03_tqqq_volatility_decay/`](./ep03_tqqq_volatility_decay) |
| **04** | **200-Day Moving Average, 10-Month SMA & '10 Best Days' Myth** | `SPY, ^IRX, ^GSPC` (`1993-11-12` – `2026-11-24`, `8,314` bars; `1950+`, `19,147` bars) | Daily 200-SMA halved MaxDD (`-55.19%` → `-22.6%`) yet lagged by `$109,018.40` (`215` switches); Monthly 10-SMA cut switches `78.6%` (`46`) to `$217,539.97` (`0.48` Sharpe); **`10/10`** best days clustered below 200-SMA. | [Full Video](https://youtu.be/-Ra3StPvdk8) · [Short #1](https://youtube.com/shorts/OUxR7Kc7qk0) · [Short #2](https://youtube.com/shorts/oBea3Nj5eAA) · [Short #3](https://youtube.com/shorts/VccSa9S4oyY) · [Study (EN)](https://tolgahas.com/en/projects/algovantages/200-day-moving-average-volatility-clustering/) · [Study (TR)](https://tolgahas.com/projeler/algovantages/200-day-moving-average-volatility-clustering/) | [`ep04_sma200_trend_filter/`](./ep04_sma200_trend_filter) |
| **05** | **SCHD vs. VOO vs. VIG: Dividend Growth, Tax Drag & Snowball** | `SCHD, VOO, VIG` (`2011-10-20` – `2026-12-02`, `3,801` bars) | `VOO` (`$79,384.83`, `14.69%` CAGR) topped `SCHD` (`$68,909.38`, `19.28%` YoC) & `VIG` (`$63,681.16`); `50/50` blend won Sharpe (**`0.68`**); `15%` dividend tax widened VOO's lead to `$12,166.27`; `4%` SWR paid `97.0%` via SCHD dividends. | [Full Video](https://youtu.be/ucNoUdi7HxA) · [Study (EN)](https://tolgahas.com/en/projects/algovantages/schd-vs-voo-dividend-growth/) · [Study (TR)](https://tolgahas.com/projeler/algovantages/schd-vs-voo-dividend-growth/) | [`ep05_schd_voo_dividend_growth/`](./ep05_schd_voo_dividend_growth) |
| **06** | **60/40 vs. All-Weather vs. Golden Butterfly (`22-Year Backtest`)** | `SPY, VBR, TLT, SHY, GLD` (`2004-11-18` – `2026-12-04`, `5,546` bars; `IJS/IEF/DBC` checks) | Golden Butterfly (`$50,534.66`, **`0.43`** top Sharpe, **`4.40`** Ulcer) beat All-Weather (`$42,622.60`) by `+$7,912.06`; 2022 `SPY–TLT` flipped from `-0.475` to `+0.089` (60/40 `-23.30%` vs. Butterfly `-12.59%`). | [Full Video](https://youtu.be/7m3BJB_qaKw) · [Study (EN)](https://tolgahas.com/en/projects/algovantages/all-weather-vs-golden-butterfly/) · [Study (TR)](https://tolgahas.com/projeler/algovantages/all-weather-vs-golden-butterfly/) | [`ep06_all_weather_golden_butterfly/`](./ep06_all_weather_golden_butterfly) |
| **07** | **90% SCHD + 10% TQQQ vs. 100% VOO (`15-Year Barbell`)** | `SCHD, TQQQ, VOO, QQQ` (`2011-10-20` – `2026-12-14`, `3,809` bars; `2000–2011` synthetic `IVE/DVY/^IRX` check) | Annual 90/10 (`$112,043.77`, `0.74` Sharpe) beat VOO (`$74,818.81`) by `+$37,224.96` (`95.9%` rolling 5Y win rate); No-Rebal drifted to `67.44%` TQQQ and dropped **`-58.97%`** in 2022; 2000–2011 stress **`-65.70%`**. | [Full Video](https://youtu.be/6q4U7Z-HFTc) · [Short #1](https://youtube.com/shorts/zgDHDEJA4rw) · [Study (EN)](https://tolgahas.com/en/projects/algovantages/schd-tqqq-barbell-backtest/) · [Study (TR)](https://tolgahas.com/projeler/algovantages/schd-tqqq-barbell-backtest/) | [`ep07_schd_tqqq_barbell/`](./ep07_schd_tqqq_barbell) |
| **08** | **JEPI & JEPQ 8%–11%: 2008 Crash & Tax Stress Test** | `JEPI, JEPQ, SPY, QQQ, SCHD, ^VIX` (`2000-01-03` – `2026-12-21`, `6,783` bars; real ETF era + calibrated proxy) | Real JEPI DRIP (`$196,976.35`, `24%`/`32%` tax cut to `$173.7K`/`$167.3K`) trailed SPY (`$272,180.23`) & SCHD (`$247,770.30` taxed); Oct 2007 GFC proxy Spend fell **`-57.46%`** (`$42,538`) & paycheck dropped **`-35.21%`** (`$919` → `$595/mo`). | [Study (EN)](https://tolgahas.com/en/projects/algovantages/jepi-jepq-2008-crash-stress-test/) · [Study (TR)](https://tolgahas.com/projeler/algovantages/jepi-jepq-2008-crash-stress-test/) | [`ep08_jepi_jepq_crash/`](./ep08_jepi_jepq_crash) |

---

## Quickstart

```bash
git clone https://github.com/TolgaHAS/algovantages-backtests.git
cd algovantages-backtests
pip install -r requirements.txt

# Run Episode 01
python ep01_buy_the_dip/buy_the_dip_backtest.py

# Run Episode 02
python ep02_markowitz_portfolio/markowitz_global_backtest.py

# Run Episode 03
python ep03_tqqq_volatility_decay/tqqq_volatility_decay_backtest.py

# Run Episode 04
python ep04_sma200_trend_filter/sma200_volatility_clustering_backtest.py

# Run Episode 05
python ep05_schd_voo_dividend_growth/schd_voo_dividend_backtest.py

# Run Episode 06
python ep06_all_weather_golden_butterfly/all_weather_golden_butterfly_backtest.py

# Run Episode 07
python ep07_schd_tqqq_barbell/schd_tqqq_barbell_backtest.py

# Run Episode 08
python ep08_jepi_jepq_crash/jepi_jepq_crash_backtest.py
```

---

## Author & Links
- **Author:** Tolga Has (10+ Years Banking, Quantitative Finance & Python)
- **Website & Written Research Briefs:** [tolgahas.com](https://tolgahas.com) · [AlgoVantages Research Hub](https://tolgahas.com/en/projects/algovantages/)
- **YouTube Channel:** [@AlgoVantages](https://www.youtube.com/@AlgoVantages)

---

## Disclaimer
**Educational & Quantitative Research Only. Not Financial Advice.**  
All scripts and historical backtest results in this repository are provided strictly for educational and reproducible research purposes. Historical performance does not guarantee future results.
