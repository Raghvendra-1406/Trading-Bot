import matplotlib.pyplot as plt
import os
from pathlib import Path

from src.validation import ensure_columns, ensure_dataframe


def plot_pnl_by_sentiment(df, save_path):
    """
    Create a bar chart for total PnL by sentiment.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing sentiment labels.
    save_path: str | Path
        Directory where the chart should be saved.

    Returns:
    None
        Saves the chart to disk.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["classification", "Closed PnL"], "Merged data")
    Path(save_path).mkdir(parents=True, exist_ok=True)

    pnl = (
        df.groupby("classification")["Closed PnL"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))
    pnl.plot(kind="bar")
    plt.title("Total PnL by Market Sentiment")
    plt.ylabel("PnL")
    plt.tight_layout()

    plt.savefig(
        os.path.join(save_path, "pnl_by_sentiment.png")
    )

    plt.close()


def plot_volume_by_sentiment(df, save_path):
    """
    Create a bar chart for total traded volume by sentiment.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing sentiment labels.
    save_path: str | Path
        Directory where the chart should be saved.

    Returns:
    None
        Saves the chart to disk.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["classification", "Size USD"], "Merged data")
    Path(save_path).mkdir(parents=True, exist_ok=True)

    volume = (
        df.groupby("classification")["Size USD"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(8, 5))
    volume.plot(kind="bar")
    plt.title("Trading Volume by Sentiment")
    plt.ylabel("Volume USD")
    plt.tight_layout()

    plt.savefig(
        os.path.join(save_path, "volume_by_sentiment.png")
    )

    plt.close()


def plot_top_traders(summary_df, save_path):
    """
    Create a bar chart for the top traders by net PnL.

    Parameters:
    summary_df: pandas.DataFrame
        Trader summary data.
    save_path: str | Path
        Directory where the chart should be saved.

    Returns:
    None
        Saves the chart to disk.
    """

    ensure_dataframe(summary_df, "Trader summary")
    ensure_columns(summary_df, ["Account", "Net_PnL"], "Trader summary")
    Path(save_path).mkdir(parents=True, exist_ok=True)

    top = (
        summary_df.sort_values(
            by="Net_PnL",
            ascending=False
        )
        .head(10)
    )

    plt.figure(figsize=(10, 6))

    plt.bar(
        top["Account"],
        top["Net_PnL"]
    )

    plt.xticks(rotation=90)

    plt.title("Top 10 Traders by PnL")

    plt.tight_layout()

    plt.savefig(
        os.path.join(save_path, "top_traders.png")
    )

    plt.close()


def plot_average_pnl(df, save_path):
    """
    Create a bar chart for average PnL per trade by sentiment.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing sentiment labels.
    save_path: str | Path
        Directory where the chart should be saved.

    Returns:
    None
        Saves the chart to disk.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["classification", "Closed PnL"], "Merged data")
    Path(save_path).mkdir(parents=True, exist_ok=True)

    avg_pnl = (
        df.groupby("classification")
        ["Closed PnL"]
        .mean()
    )

    plt.figure(figsize=(8,5))

    avg_pnl.plot(kind="bar")

    plt.title(
        "Average PnL Per Trade by Sentiment"
    )

    plt.ylabel("Average PnL")

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            save_path,
            "average_pnl_by_sentiment.png"
        )
    )

    plt.close()


def plot_top_5_coins_by_pnl(df, save_path):
    """
    Create a bar chart for the top five coins by realized PnL.

    Parameters:
    df: pandas.DataFrame
        Merged dataset containing coin-level trades.
    save_path: str | Path
        Directory where the chart should be saved.

    Returns:
    None
        Saves the chart to disk.
    """

    ensure_dataframe(df, "Merged data")
    ensure_columns(df, ["Coin", "Closed PnL"], "Merged data")
    Path(save_path).mkdir(parents=True, exist_ok=True)

    top_5_coins = (
        df.groupby("Coin")["Closed PnL"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    plt.figure(figsize=(10, 6))
    top_5_coins.plot(kind="bar", color="#1f77b4")
    plt.title("Top 5 Coins by Realized Closed PnL")
    plt.ylabel("Closed PnL")
    plt.tight_layout()

    plt.savefig(
        os.path.join(save_path, "top_5_coins_by_pnl.png")
    )

    plt.close()