from src.config import *

from src.data_loader import (
    load_trader_data,
    load_sentiment_data
)

from src.data_cleaning import (
    clean_trader_data,
    clean_sentiment_data
)

from src.data_merger import merge_datasets

from src.trader_analysis import (
    trader_summary,
    win_rate_analysis
)

from src.sentiment_analysis import (
    pnl_by_sentiment,
    win_rate_by_sentiment
)

from src.visualization import (
    plot_pnl_by_sentiment,
    plot_volume_by_sentiment,
    plot_top_traders,
    plot_average_pnl,
    plot_top_5_coins_by_pnl
)

from src.advanced_insights import (
    coin_sentiment_analysis,
    coin_performance_by_sentiment,
    top_coins,
    top_trader_by_sentiment,
    top_traders_per_sentiment,
    sentiment_strategy_summary
)

from src.report_generator import export_csv


def main():
    """
    Run the full crypto sentiment analysis pipeline.

    Parameters:
    None

    Returns:
    None
        Produces CSV exports, charts, and console summaries.
    """

    OUTPUT_CSV_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    OUTPUT_CHARTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    PROCESSED_DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print("Loading datasets...")

    trader_df = load_trader_data(
        TRADER_DATA_PATH
    )

    sentiment_df = load_sentiment_data(
        SENTIMENT_DATA_PATH
    )

    print("Cleaning datasets...")

    trader_df = clean_trader_data(
        trader_df
    )

    sentiment_df = clean_sentiment_data(
        sentiment_df
    )

    print("Merging datasets...")

    merged_df = merge_datasets(
        trader_df,
        sentiment_df
    )

    merged_df.to_csv(
        MERGED_DATA_PATH,
        index=False
    )

    trader_df.to_csv(
        CLEANED_TRADER_PATH,
        index=False
    )
    
    print("\nMerged Data Shape:", merged_df.shape)
    print("\nSentiment Distribution:")
    print(merged_df["classification"].value_counts(dropna=False))

    print("Running trader analysis...")

    trader_stats = trader_summary(
        merged_df
    )

    win_rate_stats = win_rate_analysis(
        merged_df
    )

    sentiment_stats = pnl_by_sentiment(
        merged_df
    )

    sentiment_win_rate = win_rate_by_sentiment(
        merged_df
    )

    print("Running advanced insights...")

    coin_analysis = coin_sentiment_analysis(
        merged_df
    )

    coin_performance_df = coin_performance_by_sentiment(
        merged_df
    )

    top_coin_stats = top_coins(
        merged_df
    )

    top_traders_sentiment = top_trader_by_sentiment(
        merged_df
    )

    top_traders_each_sentiment = top_traders_per_sentiment(
        merged_df
    )

    strategy_summary_df = sentiment_strategy_summary(
        merged_df
    )

    export_csv(
        trader_stats,
        OUTPUT_CSV_DIR,
        "trader_summary.csv"
    )

    export_csv(
        win_rate_stats,
        OUTPUT_CSV_DIR,
        "win_rate_summary.csv"
    )

    export_csv(
        sentiment_stats,
        OUTPUT_CSV_DIR,
        "sentiment_summary.csv"
    )

    export_csv(
        sentiment_win_rate,
        OUTPUT_CSV_DIR,
        "sentiment_win_rate.csv"
    )


    export_csv(
    coin_analysis,
    OUTPUT_CSV_DIR,
    "coin_sentiment_analysis.csv"
    )

    export_csv(
        coin_performance_df,
        OUTPUT_CSV_DIR,
        "coin_performance_by_sentiment.csv"
    )

    export_csv(
        top_coin_stats,
        OUTPUT_CSV_DIR,
        "top_coins.csv"
    )

    export_csv(
        top_traders_sentiment,
        OUTPUT_CSV_DIR,
        "top_trader_by_sentiment.csv"
    )

    export_csv(
        top_traders_each_sentiment,
        OUTPUT_CSV_DIR,
        "top_traders_per_sentiment.csv"
    )

    export_csv(
        strategy_summary_df,
        OUTPUT_CSV_DIR,
        "strategy_summary.csv"
    )

    print("Generating charts...")

    plot_pnl_by_sentiment(
        merged_df,
        OUTPUT_CHARTS_DIR
    )

    plot_volume_by_sentiment(
        merged_df,
        OUTPUT_CHARTS_DIR
    )

    plot_top_traders(
        trader_stats,
        OUTPUT_CHARTS_DIR
    )

    plot_average_pnl(
        merged_df,
        OUTPUT_CHARTS_DIR
    )

    plot_top_5_coins_by_pnl(
        merged_df,
        OUTPUT_CHARTS_DIR
    )

    print("Analysis Completed Successfully")

    print("\n===== KEY INSIGHTS =====")

    best_total_sentiment = sentiment_stats.sort_values(
        "Total_PnL",
        ascending=False
    ).head(1)

    best_average_sentiment = sentiment_stats.sort_values(
        "Average_PnL",
        ascending=False
    ).head(1)

    top_5_coins = top_coin_stats.head(5)

    top_5_traders = trader_stats.sort_values(
        "Net_PnL",
        ascending=False
    ).head(5)

    print("Best sentiment by Total PnL:")
    print(best_total_sentiment.to_string(index=False))

    print("\nBest sentiment by Average PnL:")
    print(best_average_sentiment.to_string(index=False))

    print("\nTop 5 coins:")
    print(top_5_coins.to_string(index=False))

    print("\nTop 5 traders overall:")
    print(top_5_traders.to_string(index=False))

    print("\nMost profitable coin for each sentiment category:")
    for sentiment in SENTIMENT_ORDER:
        sentiment_rows = coin_performance_df[
            coin_performance_df["classification"] == sentiment
        ]

        if sentiment_rows.empty:
            print(f"- {sentiment}: No data available")
            continue

        best_coin = sentiment_rows.iloc[0]
        print(
            f"- {sentiment}: {best_coin['Coin']} | "
            f"Total_PnL={best_coin['Total_PnL']:.2f} | "
            f"Trades={int(best_coin['Total_Trades'])}"
        )

    print("\nTop traders per sentiment:")
    print(top_traders_each_sentiment.head(20).to_string(index=False))


if __name__ == "__main__":
    main()