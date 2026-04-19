# 📈 S&P 500 Stock Market Volatility & Risk Analysis

**Author:** Ishika Pancholi  
**Tools:** Python · pandas · NumPy · Matplotlib · Seaborn  
**Domain:** Financial Analytics · Quantitative Risk  
**Dataset:** Geometric Brownian Motion (GBM) simulation calibrated to real S&P 500 parameters

---

## 🎯 Project Overview

This project builds a full financial risk analysis pipeline across 10 major S&P 500 stocks from 2019 to 2024. It applies quantitative finance metrics — the same ones used by risk analysts and portfolio managers — to evaluate which stocks delivered the best risk-adjusted returns, which carried the most danger, and how they correlate with each other.

The goal: go beyond simple price charts and answer the question every portfolio manager actually asks — **"Am I being compensated enough for the risk I'm taking?"**

---

## 📊 Stocks Analyzed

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

---

## 🔬 Metrics Calculated

| Metric | What It Measures |
|--------|-----------------|
| **Annualized Return** | Average yearly gain |
| **Annualized Volatility** | Standard deviation of daily returns × √252 |
| **Sharpe Ratio** | Return per unit of risk (vs 4.5% risk-free rate) |
| **Max Drawdown** | Worst peak-to-trough loss |
| **Beta** | Sensitivity to market movements |
| **30-Day Rolling Volatility** | Recent risk trend |
| **Correlation Matrix** | Diversification analysis across stocks |

---

## 📈 Key Findings

- **MSFT** had the best risk-adjusted return with a Sharpe Ratio of **1.80** — high return, controlled volatility
- **TSLA** was the most volatile stock at **64.4% annualized volatility** — nearly 3× the market average
- **META** suffered the worst drawdown at **-70.1%** peak-to-trough — highlighting the danger of high-volatility tech
- **JNJ** was the most defensive stock at only **13.4% volatility** — ideal for capital preservation
- The correlation matrix reveals **tech stocks move together** — a portfolio of only tech names is less diversified than it appears

---

## 📁 Project Structure

```
stock-risk-analysis/
│
├── stock_risk_analysis.py    ← Main pipeline (data → metrics → charts)
├── stock_prices.csv          ← Simulated daily price data (1,305 rows × 10 stocks)
├── daily_returns.csv         ← Calculated daily returns
├── risk_metrics.csv          ← Full risk metrics summary table
├── risk_dashboard.png        ← 5-panel risk dashboard
├── rolling_volatility.png    ← 30-day rolling volatility chart
└── README.md
```

---

## 🛠️ How to Run

```bash
# 1. Clone the repository
git clone https://github.com/ishikap1510/stock-risk-analysis.git
cd stock-risk-analysis

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn scipy

# 3. Run the pipeline
python3 stock_risk_analysis.py
```

**To use live data instead of simulated data**, replace the data generation block with:
```python
import yfinance as yf
tickers = ['AAPL','MSFT','GOOGL','AMZN','META','JPM','BAC','JNJ','XOM','TSLA']
df = yf.download(tickers, start='2019-01-01', end='2024-01-01')['Close']
```

---

## 📊 Visualizations

### Risk Dashboard
![Risk Dashboard](risk_dashboard.png)

### 30-Day Rolling Volatility
![Rolling Volatility](rolling_volatility.png)

---

## 💡 What I Learned

- How to build a full ETL pipeline on financial time series data
- How Sharpe Ratio and Max Drawdown are calculated and interpreted in real portfolio contexts
- How correlation analysis informs diversification decisions
- Why volatility clustering matters — the COVID-19 crash spike is clearly visible in rolling volatility
- How to communicate financial risk visually to non-technical stakeholders

---

## 🔗 Connect

**LinkedIn:** [linkedin.com/in/ishika-pancholi](https://linkedin.com/in/ishika-pancholi)  
**GitHub:** [github.com/ishikap1510](https://github.com/ishikap1510)

---

*This project uses simulated data generated via Geometric Brownian Motion with parameters calibrated to real historical S&P 500 stock characteristics. It is intended for educational and portfolio demonstration purposes only. Not financial advice.*
