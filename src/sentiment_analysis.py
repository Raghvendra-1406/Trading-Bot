import pandas as pd


def pnl_by_sentiment(df):

    result = (
        df.groupby("classification")
        .agg(
            Total_Trades=("Account", "count"),
            Total_PnL=("Closed PnL", "sum"),
            Average_PnL=("Closed PnL", "mean"),
            Total_Volume=("Size USD", "sum")
        )
        .reset_index()
    )

    return result


def win_rate_by_sentiment(df):

    result = (
        df.groupby("classification")
        .agg(
            Trades=("Closed PnL", "count"),
            Wins=("Closed PnL", lambda x: (x > 0).sum())
        )
        .reset_index()
    )

    result["Win_Rate"] = (
        result["Wins"] / result["Trades"]
    ) * 100

    return result


def trader_performance_by_sentiment(df):

    result = (
        df.groupby(["classification", "Account"])
        .agg(
            Net_PnL=("Closed PnL", "sum"),
            Trade_Count=("Account", "count")
        )
        .reset_index()
    )

    return result

def leverage_by_sentiment(df):

    return (
        df.groupby("classification")
        .agg(
            Average_Leverage=("Start Position", "mean")
        )
        .reset_index()
    )