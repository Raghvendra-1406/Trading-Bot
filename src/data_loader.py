import pandas as pd
from pandas.errors import EmptyDataError

from src.validation import ensure_dataframe, ensure_file_exists


def load_trader_data(file_path):
    """
    Load the trader dataset from a CSV file.

    Parameters:
    file_path: str | Path
        Path to the trader CSV file.

    Returns:
    pandas.DataFrame
        Loaded trader data.
    """

    validated_path = ensure_file_exists(
        file_path,
        "Trader data file",
        fallback_names=("historical_data.csv",)
    )

    try:
        df = pd.read_csv(validated_path)
    except EmptyDataError as exc:
        raise ValueError(f"Trader data file is empty: {validated_path}") from exc

    return ensure_dataframe(df, "Trader data")


def load_sentiment_data(file_path):
    """
    Load the sentiment dataset from a CSV file.

    Parameters:
    file_path: str | Path
        Path to the sentiment CSV file.

    Returns:
    pandas.DataFrame
        Loaded sentiment data.
    """

    validated_path = ensure_file_exists(file_path, "Sentiment data file")

    try:
        df = pd.read_csv(validated_path)
    except EmptyDataError as exc:
        raise ValueError(f"Sentiment data file is empty: {validated_path}") from exc

    return ensure_dataframe(df, "Sentiment data")