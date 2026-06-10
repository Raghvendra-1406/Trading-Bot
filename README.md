# Crypto Trading vs Market Sentiment Analysis 

## Overview

This project analyzes the relationship between **Bitcoin market sentiment (Fear & Greed Index)** and **trader performance (Hyperliquid historical data)**.

The goal is to uncover hidden patterns between market emotions and trading profitability.

---

## Problem Statement

Given:
1. Bitcoin Fear & Greed Index (Sentiment Data)
2. Historical Trader Execution Data

We aim to:
- Analyze trader profitability under different market sentiments
- Identify hidden patterns in trading behavior
- Determine which coins perform best in different sentiment conditions
- Generate actionable trading insights

---

## Dataset

# Dataset Information

This project uses two datasets:

## 1. Hyperliquid Trader Data
- Source: Provided in assignment
- Not included due to large file size

## 2. Fear & Greed Index
- Source: https://drive.google.com/...

## How to use

Download datasets from provided links and place them in this folder:
data/raw/

# Dataset Details

### 1. Fear & Greed Index
- Columns: Date, Classification (Fear, Greed, Extreme Fear, Extreme Greed, Neutral)

### 2. Trader Data
- Columns: account, coin, execution price, size, side, timestamp, closedPnL, leverage, etc.

---

## Project Structure


crypto-sentiment-analysis/
│
├── src/
├── data/
├── outputs/
│ ├── csv/
│ └── charts/
│
├── main.py
├── requirements.txt
├── README.md
├── final_report.md




---

## Key Insights

- Fear periods generated the highest total profits (~$3.36M)
- Extreme Greed had the highest average profit per trade (~$67.89)
- Trading activity was highest during Fear periods
- Certain coins dominate specific sentiment regimes:
  - HYPE → Fear & Extreme Fear
  - @107 → Greed & Extreme Greed
- A small number of traders consistently perform well across all market conditions

---

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
2. Run pipeline
python main.py
Outputs Generated
CSV Files
trader_summary.csv
sentiment_summary.csv
coin_sentiment_analysis.csv
strategy_summary.csv
top_coins.csv
top_traders_per_sentiment.csv
Charts
pnl_by_sentiment.png
volume_by_sentiment.png
average_pnl_by_sentiment.png
top_traders.png
Tech Stack
Python
Pandas
NumPy
Matplotlib
Seaborn
Author

Data Science Assignment – Web3 Trading Analysis


---

# 3. final_report.md (IMPORTANT INSIGHT FILE)

```markdown id="report1"
# Final Report: Trader Performance vs Market Sentiment

## Objective

To analyze how Bitcoin market sentiment (Fear & Greed Index) impacts trader profitability using Hyperliquid historical trading data.

---

## Key Findings

### 1. Fear Drives Highest Total Profit

Fear periods generated the highest cumulative trading profit (~$3.36M).

➡ Interpretation:
Market uncertainty leads to higher trading opportunities and volatility-based profits.

---

### 2. Extreme Greed Produces Best Trades

Extreme Greed had the highest average profit per trade (~$67.89).

➡ Interpretation:
Bullish markets lead to fewer but higher-quality profitable trades.

---

### 3. Trading Activity Peaks During Fear

Fear had the highest number of trades (61,837).

➡ Interpretation:
Traders become more active during uncertainty.

---

### 4. Coin-Level Behavior Varies by Sentiment

- HYPE dominates Fear & Extreme Fear markets
- @107 dominates Greed & Extreme Greed markets
- SOL performs well in Neutral conditions

➡ Interpretation:
Different assets respond differently to market sentiment.

---

### 5. Trader Consistency Exists

Certain wallets appear across multiple sentiment regimes, indicating:
- Strategy consistency
- Market adaptability
- Institutional-style behavior

---

## Strategic Insights

### Recommended Strategy Patterns

- Increase trading activity during Fear periods
- Focus on high-conviction trades during Extreme Greed
- Track top-performing traders across all sentiment regimes
- Use sentiment-aware coin selection

---

## Conclusion

Market sentiment has a strong measurable impact on trader profitability.

The combination of sentiment analysis + trading behavior reveals:
- When to trade
- What to trade
- Who performs consistently

This enables sentiment-driven trading strategies for better decision making.

---
