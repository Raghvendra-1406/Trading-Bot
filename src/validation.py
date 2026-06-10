from pathlib import Path

import pandas as pd


def ensure_file_exists(file_path, description="File", fallback_names=None):
    """
    Ensure an input file exists before it is read.

    Parameters:
    file_path: str | Path
        Path to the file that should exist.
    description: str
        Friendly label used in error messages.
    fallback_names: iterable[str] | None
        Alternate file names to try in the same directory.

    Returns:
    Path
        The validated path.
    """

    path = Path(file_path)

    if path.exists():
        return path

    for fallback_name in fallback_names or []:
        fallback_path = path.with_name(fallback_name)

        if fallback_path.exists():
            return fallback_path

    raise FileNotFoundError(f"{description} not found: {path}")


def ensure_dataframe(df, df_name="DataFrame"):
    """
    Validate that a value is a non-empty pandas DataFrame.

    Parameters:
    df: object
        Value to validate.
    df_name: str
        Friendly label used in error messages.

    Returns:
    pandas.DataFrame
        The validated DataFrame.
    """

    if df is None:
        raise ValueError(f"{df_name} is None. Provide a valid pandas DataFrame.")

    if not isinstance(df, pd.DataFrame):
        raise TypeError(f"{df_name} must be a pandas DataFrame.")

    if df.empty:
        raise ValueError(f"{df_name} is empty. Provide data before running the analysis.")

    return df


def ensure_columns(df, required_columns, df_name="DataFrame"):
    """
    Validate that a DataFrame contains the required columns.

    Parameters:
    df: pandas.DataFrame
        DataFrame to validate.
    required_columns: iterable[str]
        Columns that must be present.
    df_name: str
        Friendly label used in error messages.

    Returns:
    None
        Raises an exception if validation fails.
    """

    missing_columns = [column for column in required_columns if column not in df.columns]

    if missing_columns:
        missing_text = ", ".join(missing_columns)
        raise ValueError(f"{df_name} is missing required columns: {missing_text}")