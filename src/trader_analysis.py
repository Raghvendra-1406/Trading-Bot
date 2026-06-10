import pandas as pd

from src.validation import ensure_columns, ensure_dataframe


def trader_summary(df):
    """
    Summarize trader performance across all trades.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing trader activity.

    Returns:
    pandas.DataFrame
        Trader-level summary metrics.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["Account", "Closed PnL", "Size USD"], "Merged data")

    summary = (
        df.groupby("Account")
        .agg(
            Total_Trades=("Account", "count"),
            Net_PnL=("Closed PnL", "sum"),
            Avg_PnL=("Closed PnL", "mean"),
            Total_Volume=("Size USD", "sum")
        )
        .reset_index()
    )

    return summary


def top_profitable_traders(df, n=10):
    """
    Return the top traders ranked by total realized PnL.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing trader activity.
    n: int
        Number of traders to return.

    Returns:
    pandas.Series
        Series of the top trader PnL totals.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["Account", "Closed PnL"], "Merged data")

    if n <= 0:
        raise ValueError("n must be a positive integer.")

    return (
        df.groupby("Account")["Closed PnL"]
        .sum()
        .sort_values(ascending=False)
        .head(n)
    )


def win_rate_analysis(df):
    """
    Calculate win rate statistics for each trader.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing trader activity.

    Returns:
    pandas.DataFrame
        Win rate metrics per trader.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["Account", "Closed PnL"], "Merged data")

    stats = (
        df.groupby("Account")
        .agg(
            Total_Trades=("Closed PnL", "count"),
            Winning_Trades=("Closed PnL", lambda x: (x > 0).sum())
        )
    )

    stats["Win_Rate"] = (
        stats["Winning_Trades"]
        / stats["Total_Trades"]
    ) * 100

    return stats.reset_index()