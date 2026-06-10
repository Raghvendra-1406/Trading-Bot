import pandas as pd

from src.config import SENTIMENT_ORDER
from src.validation import ensure_columns, ensure_dataframe


def coin_sentiment_analysis(df):
    """
    Summarize coin performance within each sentiment category using legacy column names.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing coin and sentiment information.

    Returns:
    pandas.DataFrame
        Coin-by-sentiment summary using legacy column labels.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["classification", "Coin", "Closed PnL", "Size USD"], "Merged data")

    return (
        df.groupby(["classification", "Coin"])
        .agg(
            Trades=("Coin", "count"),
            Total_PnL=("Closed PnL", "sum"),
            Avg_PnL=("Closed PnL", "mean"),
            Volume=("Size USD", "sum")
        )
        .reset_index()
    )


def coin_performance_by_sentiment(df):
    """
    Identify the most profitable coins within each sentiment category.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing coin and sentiment information.

    Returns:
    pandas.DataFrame
        Coin performance by sentiment with normalized column names.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["classification", "Coin", "Closed PnL", "Size USD"], "Merged data")

    result = (
        df.groupby(["classification", "Coin"])
        .agg(
            Total_Trades=("Coin", "count"),
            Total_PnL=("Closed PnL", "sum"),
            Average_PnL=("Closed PnL", "mean"),
            Total_Volume=("Size USD", "sum")
        )
        .reset_index()
    )

    sentiment_rank = {sentiment: index for index, sentiment in enumerate(SENTIMENT_ORDER)}
    result["_sentiment_rank"] = result["classification"].map(sentiment_rank).fillna(len(sentiment_rank))
    result = result.sort_values(
        ["_sentiment_rank", "Total_PnL"],
        ascending=[True, False]
    ).drop(columns=["_sentiment_rank"])

    return result[["classification", "Coin", "Total_Trades", "Total_PnL", "Average_PnL", "Total_Volume"]]


def top_coins(df, top_n=10):
    """
    Return the top coins ranked by total realized PnL.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing coin performance.
    top_n: int
        Number of rows to return.

    Returns:
    pandas.DataFrame
        Top coins by realized PnL.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["Coin", "Closed PnL"], "Merged data")

    if top_n <= 0:
        raise ValueError("top_n must be a positive integer.")

    return (
        df.groupby("Coin")["Closed PnL"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
        .reset_index()
    )


def sentiment_summary(df):
    """
    Summarize sentiment-level trading performance.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing sentiment labels.

    Returns:
    pandas.DataFrame
        Summary metrics per sentiment category.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["classification", "Account", "Closed PnL", "Size USD"], "Merged data")

    return (
        df.groupby("classification")
        .agg(
            Total_Trades=("Account", "count"),
            Total_PnL=("Closed PnL", "sum"),
            Average_PnL=("Closed PnL", "mean"),
            Total_Volume=("Size USD", "sum")
        )
        .reset_index()
    )


def top_trader_by_sentiment(df):
    """
    Rank trader and sentiment combinations by total realized PnL.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing trader and sentiment information.

    Returns:
    pandas.DataFrame
        Combined trader and sentiment ranking.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["classification", "Account", "Closed PnL"], "Merged data")

    result = (
        df.groupby(
            ["classification", "Account"]
        )["Closed PnL"]
        .sum()
        .reset_index()
    )

    return result.sort_values(
        "Closed PnL",
        ascending=False
    )


def top_traders_per_sentiment(df):
    """
    Return the top traders for each sentiment category.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing trader and sentiment information.

    Returns:
    pandas.DataFrame
        Top traders grouped by sentiment.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["classification", "Account", "Closed PnL"], "Merged data")

    result = (
        df.groupby(
            ["classification", "Account"]
        )["Closed PnL"]
        .sum()
        .reset_index()
    )

    result = (
        result.sort_values(
            ["classification", "Closed PnL"],
            ascending=[True, False]
        )
    )

    return (
        result.groupby("classification")
        .head(10)
    )


def sentiment_strategy_summary(df):
    """
    Summarize trading strategy performance for each sentiment category.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing sentiment labels and trade outcomes.

    Returns:
    pandas.DataFrame
        Strategy metrics by sentiment.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["classification", "Account", "Closed PnL", "Size USD"], "Merged data")

    summary = (
        df.groupby("classification")
        .agg(
            Trades=("Account", "count"),
            Total_PnL=("Closed PnL", "sum"),
            Avg_PnL=("Closed PnL", "mean"),
            Total_Volume=("Size USD", "sum")
        )
        .reset_index()
    )

    summary["PnL_per_Trade"] = (
        summary["Total_PnL"] / summary["Trades"].where(summary["Trades"] != 0)
    )

    summary["PnL_per_Volume"] = (
        summary["Total_PnL"] / summary["Total_Volume"].where(summary["Total_Volume"] != 0)
    )

    return summary[["classification", "Trades", "Total_PnL", "Avg_PnL", "Total_Volume", "PnL_per_Trade", "PnL_per_Volume"]]