"""
=============================================================
S&P 500 Stock Market Volatility & Risk Analysis
=============================================================
Author      : Ishika Pancholi
GitHub      : github.com/ishikap1510
Description : End-to-end financial risk analysis pipeline
              covering volatility, Sharpe Ratio, Beta,
              Max Drawdown, and correlation analysis across
              10 major S&P 500 stocks (2019–2024).
Data Source : Simulated via Geometric Brownian Motion (GBM)
              using real-world calibrated parameters.
              Replace with yfinance for live data.
Tools       : Python, pandas, numpy, matplotlib, seaborn
=============================================================
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import os

# ─────────────────────────────────────────────
# STEP 1: GENERATE / LOAD STOCK PRICE DATA
# ─────────────────────────────────────────────
print("=" * 55)
print("  S&P 500 Risk Analysis Pipeline — Ishika Pancholi")
print("=" * 55)

np.random.seed(42)
dates = pd.date_range(start='2019-01-01', end='2024-01-01', freq='B')

# Calibrated parameters based on real historical data
stocks = {
    'AAPL':  {'start': 150,  'drift': 0.28, 'vol': 0.25},
    'MSFT':  {'start': 100,  'drift': 0.32, 'vol': 0.22},
    'GOOGL': {'start': 1100, 'drift': 0.24, 'vol': 0.23},
    'AMZN':  {'start': 1700, 'drift': 0.22, 'vol': 0.28},
    'META':  {'start': 150,  'drift': 0.18, 'vol': 0.35},
    'JPM':   {'start': 95,   'drift': 0.12, 'vol': 0.20},
    'BAC':   {'start': 25,   'drift': 0.10, 'vol': 0.22},
    'JNJ':   {'start': 130,  'drift': 0.05, 'vol': 0.14},
    'XOM':   {'start': 70,   'drift': 0.08, 'vol': 0.24},
    'TSLA':  {'start': 60,   'drift': 0.45, 'vol': 0.65},
}

price_data = {}
for ticker, params in stocks.items():
    dt = 1 / 252
    returns_sim = np.random.normal(
        params['drift'] * dt,
        params['vol'] * np.sqrt(dt),
        len(dates)
    )
    price_data[ticker] = params['start'] * np.exp(np.cumsum(returns_sim))

df = pd.DataFrame(price_data, index=dates)
df.index.name = 'Date'
print(f"\n[1] Data loaded: {df.shape[0]} trading days × {df.shape[1]} stocks")

# ─────────────────────────────────────────────
# STEP 2: CALCULATE DAILY RETURNS (ETL STEP)
# ─────────────────────────────────────────────
returns = df.pct_change().dropna()
print(f"[2] Daily returns calculated: {returns.shape}")

# ─────────────────────────────────────────────
# STEP 3: RISK METRICS CALCULATION
# ─────────────────────────────────────────────
print("\n[3] Computing risk metrics...")

# Annualized volatility (σ × √252)
volatility = returns.std() * np.sqrt(252)

# Annualized mean return
annual_return = returns.mean() * 252

# Sharpe Ratio (risk-free rate ≈ 4.5%, 2023 avg)
risk_free_rate = 0.045
sharpe = (annual_return - risk_free_rate) / volatility

# Maximum Drawdown
def max_drawdown(price_series):
    rolling_max = price_series.cummax()
    drawdown = (price_series - rolling_max) / rolling_max
    return drawdown.min()

max_dd = pd.Series({t: max_drawdown(df[t]) for t in df.columns})

# Beta vs equal-weighted market
market_returns = returns.mean(axis=1)
betas = {}
for ticker in returns.columns:
    cov = np.cov(returns[ticker], market_returns)[0][1]
    var = np.var(market_returns)
    betas[ticker] = cov / var
beta_series = pd.Series(betas)

# 30-Day Rolling Volatility (last observation)
rolling_vol_30 = returns.rolling(30).std().iloc[-1] * np.sqrt(252)

# Compile summary
summary = pd.DataFrame({
    'Annual Return (%)':    (annual_return * 100).round(2),
    'Annual Volatility (%)': (volatility * 100).round(2),
    'Sharpe Ratio':          sharpe.round(3),
    'Max Drawdown (%)':      (max_dd * 100).round(2),
    'Beta':                  beta_series.round(3),
    '30d Rolling Vol (%)':   (rolling_vol_30 * 100).round(2),
}).sort_values('Sharpe Ratio', ascending=False)

print("\n=== RISK METRICS SUMMARY (Sorted by Sharpe Ratio) ===")
print(summary.to_string())

# ─────────────────────────────────────────────
# STEP 4: KEY INSIGHTS
# ─────────────────────────────────────────────
best_sharpe = summary['Sharpe Ratio'].idxmax()
worst_dd    = summary['Max Drawdown (%)'].idxmin()
most_vol    = summary['Annual Volatility (%)'].idxmax()
least_vol   = summary['Annual Volatility (%)'].idxmin()

print("\n=== KEY INSIGHTS ===")
print(f"  Best Risk-Adjusted Return (Sharpe): {best_sharpe} → {summary.loc[best_sharpe,'Sharpe Ratio']:.2f}")
print(f"  Worst Max Drawdown:                 {worst_dd} → {summary.loc[worst_dd,'Max Drawdown (%)']:.1f}%")
print(f"  Most Volatile Stock:                {most_vol} → {summary.loc[most_vol,'Annual Volatility (%)']:.1f}%")
print(f"  Least Volatile (Defensive):         {least_vol} → {summary.loc[least_vol,'Annual Volatility (%)']:.1f}%")

# ─────────────────────────────────────────────
# STEP 5: VISUALIZATIONS
# ─────────────────────────────────────────────
print("\n[5] Generating visualizations...")

COLORS = ['#2E86AB','#A23B72','#F18F01','#C73E1D','#3B1F2B',
          '#44BBA4','#E94F37','#393E41','#F5A623','#7B68EE']
BG     = '#0D1117'
CARD   = '#161B22'
GRID   = '#30363D'
TEXT   = 'white'
MUTED  = '#8B949E'

# ── Figure 1: Main Dashboard ──
fig = plt.figure(figsize=(20, 24), facecolor=BG)
fig.suptitle('S&P 500 Stock Risk & Performance Analysis  |  2019–2024',
             fontsize=22, fontweight='bold', color=TEXT, y=0.98)
gs = gridspec.GridSpec(3, 2, figure=fig, hspace=0.42, wspace=0.35)

# Plot A — Normalized Price Performance
ax1 = fig.add_subplot(gs[0, :])
ax1.set_facecolor(CARD)
normalized = df / df.iloc[0] * 100
for i, col in enumerate(normalized.columns):
    ax1.plot(normalized.index, normalized[col], label=col,
             color=COLORS[i], linewidth=1.6)
ax1.axhline(100, color=TEXT, linestyle='--', alpha=0.25, linewidth=1)
ax1.set_title('Normalized Price Performance (Base = 100)', color=TEXT, fontsize=14, pad=10)
ax1.set_xlabel('Date', color=MUTED)
ax1.set_ylabel('Indexed Price', color=MUTED)
ax1.tick_params(colors=MUTED)
ax1.spines[['top','right','left','bottom']].set_color(GRID)
ax1.legend(loc='upper left', ncol=5, fontsize=9,
           facecolor=CARD, labelcolor=TEXT, framealpha=0.8)
ax1.grid(axis='y', color=GRID, linewidth=0.5)

# Plot B — Sharpe Ratio
ax2 = fig.add_subplot(gs[1, 0])
ax2.set_facecolor(CARD)
sorted_sharpe = summary['Sharpe Ratio'].sort_values()
bar_col = ['#C73E1D' if v < 0 else '#44BBA4' for v in sorted_sharpe]
bars = ax2.barh(sorted_sharpe.index, sorted_sharpe.values,
                color=bar_col, edgecolor='none', height=0.6)
ax2.axvline(0, color=TEXT, linewidth=0.8, alpha=0.4)
ax2.set_title('Sharpe Ratio\n(Higher = Better Risk-Adjusted Return)', color=TEXT, fontsize=13, pad=10)
ax2.tick_params(colors=MUTED)
ax2.spines[['top','right','left','bottom']].set_color(GRID)
for bar, val in zip(bars, sorted_sharpe.values):
    ax2.text(val + 0.02, bar.get_y() + bar.get_height()/2,
             f'{val:.2f}', va='center', color=TEXT, fontsize=9)

# Plot C — Risk vs Return Scatter
ax3 = fig.add_subplot(gs[1, 1])
ax3.set_facecolor(CARD)
for i, ticker in enumerate(summary.index):
    x = summary.loc[ticker, 'Annual Volatility (%)']
    y = summary.loc[ticker, 'Annual Return (%)']
    s = max(abs(summary.loc[ticker, 'Sharpe Ratio']) * 200, 80)
    ax3.scatter(x, y, color=COLORS[i % len(COLORS)], s=s, zorder=5, alpha=0.85)
    ax3.annotate(ticker, (x, y), xytext=(6, 4),
                 textcoords='offset points', color=TEXT, fontsize=9)
ax3.axhline(0, color=TEXT, linestyle='--', alpha=0.25)
ax3.set_title('Risk vs Return\n(Bubble Size = |Sharpe Ratio|)', color=TEXT, fontsize=13, pad=10)
ax3.set_xlabel('Annual Volatility (%)', color=MUTED)
ax3.set_ylabel('Annual Return (%)', color=MUTED)
ax3.tick_params(colors=MUTED)
ax3.spines[['top','right','left','bottom']].set_color(GRID)
ax3.grid(color=GRID, linewidth=0.5, alpha=0.5)

# Plot D — Correlation Heatmap
ax4 = fig.add_subplot(gs[2, 0])
ax4.set_facecolor(CARD)
corr = returns.corr()
sns.heatmap(corr, ax=ax4, cmap='RdYlGn', vmin=-1, vmax=1,
            annot=True, fmt='.2f', annot_kws={'size': 8},
            linewidths=0.5, linecolor=BG,
            cbar_kws={'shrink': 0.8})
ax4.set_title('Return Correlation Matrix\n(Diversification Analysis)', color=TEXT, fontsize=13, pad=10)
ax4.tick_params(colors=MUTED, labelsize=9)

# Plot E — Max Drawdown
ax5 = fig.add_subplot(gs[2, 1])
ax5.set_facecolor(CARD)
sorted_dd = summary['Max Drawdown (%)'].sort_values()
dd_col = ['#C73E1D' if v < -40 else '#F18F01' if v < -25 else '#44BBA4' for v in sorted_dd]
bars2 = ax5.barh(sorted_dd.index, sorted_dd.values,
                 color=dd_col, edgecolor='none', height=0.6)
ax5.set_title('Maximum Drawdown\n(Worst Peak-to-Trough Loss)', color=TEXT, fontsize=13, pad=10)
ax5.tick_params(colors=MUTED)
ax5.spines[['top','right','left','bottom']].set_color(GRID)
for bar, val in zip(bars2, sorted_dd.values):
    ax5.text(val - 0.5, bar.get_y() + bar.get_height()/2,
             f'{val:.1f}%', va='center', ha='right', color=TEXT, fontsize=9)

plt.savefig('risk_dashboard.png', dpi=150, bbox_inches='tight', facecolor=BG)
print("  ✅ risk_dashboard.png saved")

# ── Figure 2: Rolling Volatility ──
fig2, ax = plt.subplots(figsize=(18, 7), facecolor=BG)
ax.set_facecolor(CARD)
rolling_vol_all = returns.rolling(30).std() * np.sqrt(252) * 100
for i, col in enumerate(rolling_vol_all.columns):
    ax.plot(rolling_vol_all.index, rolling_vol_all[col],
            label=col, color=COLORS[i], linewidth=1.5, alpha=0.85)
ax.axvline(pd.Timestamp('2020-03-01'), color='red', linestyle='--', alpha=0.6, linewidth=1.2)
ax.text(pd.Timestamp('2020-03-15'), rolling_vol_all.max().max() * 0.9,
        'COVID-19\nMarket Crash', color='red', fontsize=9)
ax.set_title('30-Day Rolling Volatility (Annualized)  |  2019–2024',
             color=TEXT, fontsize=15, pad=12)
ax.set_xlabel('Date', color=MUTED)
ax.set_ylabel('Annualized Volatility (%)', color=MUTED)
ax.tick_params(colors=MUTED)
ax.spines[['top','right','left','bottom']].set_color(GRID)
ax.legend(loc='upper right', ncol=5, fontsize=9,
          facecolor=CARD, labelcolor=TEXT, framealpha=0.8)
ax.grid(axis='y', color=GRID, linewidth=0.5, alpha=0.6)
plt.tight_layout()
plt.savefig('rolling_volatility.png', dpi=150, bbox_inches='tight', facecolor=BG)
print("  ✅ rolling_volatility.png saved")

# ─────────────────────────────────────────────
# STEP 6: EXPORT DATA
# ─────────────────────────────────────────────
df.to_csv('stock_prices.csv')
returns.to_csv('daily_returns.csv')
summary.to_csv('risk_metrics.csv')
print("\n[6] Data exported: stock_prices.csv, daily_returns.csv, risk_metrics.csv")
print("\n✅ Pipeline complete. All outputs generated successfully.")
print("=" * 55)
