# Trader Behavior vs Market Sentiment Analysis

## Objective

Analyze the relationship between trader performance and Bitcoin market sentiment using Hyperliquid trader data and the Fear & Greed Index.

## Dataset Summary

* Total Trades: 211,224
* Sentiment Coverage: 99.997%
* Sentiment Categories:

  * Extreme Fear
  * Fear
  * Neutral
  * Greed
  * Extreme Greed

## Key Findings

### 1. Fear Generated the Highest Total Profit

Fear sentiment produced the highest cumulative realized profit ($3.36M), indicating that volatile markets create more trading opportunities.

### 2. Extreme Greed Produced the Best Individual Trades

Extreme Greed generated the highest average PnL per trade ($67.89), suggesting traders captured larger gains during strong bullish conditions.

### 3. Trading Activity Peaks During Fear

Fear periods accounted for the highest number of trades (61,837), showing increased trader participation during uncertainty.

### 4. Most Profitable Assets

Top assets by realized PnL:

1. @107
2. HYPE
3. SOL
4. ETH
5. BTC

### 5. Consistently Profitable Traders Exist

Several traders appeared among the top performers across multiple sentiment categories, suggesting robust trading strategies independent of market sentiment.

## Strategic Recommendations

1. Increase activity during Fear periods to capitalize on volatility.
2. Focus on high-conviction setups during Extreme Greed periods.
3. Track consistently profitable traders as benchmark strategies.
4. Prioritize assets demonstrating strong sentiment-dependent profitability.

## Additional Submission Outputs

To make the project submission-ready for hiring evaluation, the pipeline now also produces:

* `outputs/csv/coin_performance_by_sentiment.csv` for coin-level profitability under each sentiment category.
* `outputs/csv/strategy_summary.csv` for sentiment strategy performance metrics.
* `outputs/charts/top_5_coins_by_pnl.png` for the top five coins by realized Closed PnL.

The analysis code also includes stronger validation for missing files, empty data, and required columns, which makes the pipeline easier to review and safer to run end-to-end.
