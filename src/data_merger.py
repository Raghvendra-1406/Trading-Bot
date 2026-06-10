from src.validation import ensure_columns, ensure_dataframe


def merge_datasets(trader_df, sentiment_df):
    """
    Merge cleaned trader and sentiment datasets on their date columns.

    Parameters:
    trader_df: pandas.DataFrame
        Cleaned trader dataset.
    sentiment_df: pandas.DataFrame
        Cleaned sentiment dataset.

    Returns:
    pandas.DataFrame
        Merged dataset.
    """

    ensure_dataframe(trader_df, "Trader data")
    ensure_dataframe(sentiment_df, "Sentiment data")
    ensure_columns(trader_df, ["Date"], "Trader data")
    ensure_columns(sentiment_df, ["date", "classification"], "Sentiment data")

    merged_df = trader_df.merge(
        sentiment_df,
        left_on="Date",
        right_on="date",
        how="left"
    )

    ensure_dataframe(merged_df, "Merged data")

    return merged_df