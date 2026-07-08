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
