import os
from pathlib import Path

from src.validation import ensure_dataframe


def export_csv(df, output_path, filename):
    """
    Export a DataFrame to a CSV file.

    Parameters:
    df: pandas.DataFrame
        Data to export.
    output_path: str | Path
        Directory where the CSV should be written.
    filename: str
        Name of the output CSV file.

    Returns:
    None
        Writes the CSV file to disk.
    """

    ensure_dataframe(df, "Export data")

    output_directory = Path(output_path)
    output_directory.mkdir(parents=True, exist_ok=True)

    file_path = os.path.join(
        output_directory,
        filename
    )

    df.to_csv(
        file_path,
        index=False
    )

    print(f"Saved: {file_path}")