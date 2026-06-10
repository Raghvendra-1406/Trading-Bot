import pandas as pd

from src.validation import ensure_columns, ensure_dataframe


def clean_trader_data(df):
    """
    Clean the raw trader dataset for analysis.

    Parameters:
    df: pandas.DataFrame
        Raw trader dataset.

    Returns:
    pandas.DataFrame
        Cleaned trader dataset.
    """

    ensure_dataframe(df, "Trader data")
    ensure_columns(
        df,
        [
            "Account",
            "Coin",
            "Timestamp IST",
            "Execution Price",
            "Size Tokens",
            "Size USD",
            "Start Position",
            "Closed PnL",
            "Fee"
        ],
        "Trader data"
    )

    df = df.copy()

    df.drop_duplicates(inplace=True)

    if df.empty:
        raise ValueError("Trader data is empty after removing duplicate rows.")

    df["Timestamp IST"] = pd.to_datetime(
        df["Timestamp IST"],
        format="%d-%m-%Y %H:%M",
        errors="coerce"
    )

    numeric_columns = [
        "Execution Price",
        "Size Tokens",
        "Size USD",
        "Start Position",
        "Closed PnL",
        "Fee"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["Date"] = df["Timestamp IST"].dt.date

    return df


def clean_sentiment_data(df):
    """
    Clean the raw sentiment dataset for analysis.

    Parameters:
    df: pandas.DataFrame
        Raw sentiment dataset.

    Returns:
    pandas.DataFrame
        Cleaned sentiment dataset.
    """

    ensure_dataframe(df, "Sentiment data")
    ensure_columns(
        df,
        ["date", "classification", "value"],
        "Sentiment data"
    )

    df = df.copy()

    df.drop_duplicates(inplace=True)

    if df.empty:
        raise ValueError("Sentiment data is empty after removing duplicate rows.")

    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    ).dt.date

    df["value"] = pd.to_numeric(
        df["value"],
        errors="coerce"
    )

    return df