# S&P 500 Stock Market Volatility & Risk Analysis

**Author:** Ishika Pancholi
**Tools:** Python, pandas, NumPy, Matplotlib, Seaborn, SciPy
**Domain:** Financial Analytics, Quantitative Risk
**Dataset:** Geometric Brownian Motion (GBM) simulation calibrated to real S&P 500 parameters (2019–2024)

## Overview

A risk analysis pipeline across 10 major S&P 500 stocks, calculating the metrics used to evaluate risk-adjusted returns, downside risk, and portfolio diversification: Sharpe ratio, max drawdown, beta, rolling volatility, and cross-stock correlation.

Data is GBM-simulated using parameters calibrated to real historical stock behavior (see "How to Run" for swapping in live data via yfinance).

## Stocks Analyzed

| Ticker | Company | Sector |
|--------|---------|--------|
| AAPL | Apple | Technology |
| MSFT | Microsoft | Technology |
| GOOGL | Alphabet | Technology |
| AMZN | Amazon | Consumer/Cloud |
| META | Meta Platforms | Social Media |
| JPM | JPMorgan Chase | Banking |
| BAC | Bank of America | Banking |
| JNJ | Johnson & Johnson | Healthcare |
| XOM | ExxonMobil | Energy |
| TSLA | Tesla | Automotive/EV |

## Metrics Calculated

| Metric | What It Measures |
|--------|-----------------|
| Annualized Return | Average yearly gain |
| Annualized Volatility | Standard deviation of daily returns × √252 |
| Sharpe Ratio | Return per unit of risk (vs 4.5% risk-free rate) |
| Max Drawdown | Worst peak-to-trough loss |
| Beta | Sensitivity to market movements |
| 30-Day Rolling Volatility | Recent risk trend |
| Correlation Matrix | Diversification analysis across stocks |

## Key Findings

- MSFT: best risk-adjusted return, Sharpe ratio of 1.80.
- TSLA: most volatile stock, 64.4% annualized volatility — nearly 3x the market average.
- META: worst drawdown, -70.1% peak-to-trough.
- JNJ: most defensive stock, 13.4% volatility.
- Correlation matrix shows tech stocks moving together — a portfolio concentrated in tech is less diversified than it looks.

## Project Structure
stock-risk-analysis/
│
├── stock_risk_analysis.py    ← Main pipeline (data → metrics → charts)
├── stock_prices.csv          ← Simulated daily price data (1,305 rows × 10 stocks)
├── daily_returns.csv         ← Calculated daily returns
├── risk_metrics.csv          ← Full risk metrics summary table
├── risk_dashboard.png        ← 5-panel risk dashboard
├── rolling_volatility.png    ← 30-day rolling volatility chart
└── README.md

## How to Run

```bash
# 1. Clone the repository
git clone https://github.com/ishikap1510/stock-risk-analysis.git
cd stock-risk-analysis

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn scipy

# 3. Run the pipeline
python3 stock_risk_analysis.py
```

To use live data instead of simulated data, replace the data generation block with:

```python
import yfinance as yf
tickers = ['AAPL','MSFT','GOOGL','AMZN','META','JPM','BAC','JNJ','XOM','TSLA']
df = yf.download(tickers, start='2019-01-01', end='2024-01-01')['Close']
```

## Visualizations

### Risk Dashboard
![Risk Dashboard](risk_dashboard.png)

### 30-Day Rolling Volatility
![Rolling Volatility](rolling_volatility.png)

## What I Learned

Building this pipeline meant working through the full ETL process on financial time series data, then implementing Sharpe ratio and max drawdown calculations the way they're actually used in portfolio analysis, not just the textbook formulas. The correlation matrix was the most useful part: it made the diversification gap between "10 stocks" and "10 correlated tech stocks" visible in a way a return chart alone doesn't. The rolling volatility chart also picks up the COVID-19 crash clearly, which was a good sanity check that the GBM calibration was behaving realistically.

## Connect

LinkedIn: [linkedin.com/in/ishika-pancholi](https://linkedin.com/in/ishika-pancholi)
GitHub: [github.com/ishikap1510](https://github.com/ishikap1510)

---

Data is simulated via Geometric Brownian Motion, calibrated to real historical S&P 500 parameters. Built for educational and portfolio purposes, not financial advice.
