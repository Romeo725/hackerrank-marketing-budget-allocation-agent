import pandas as pd


def calculate_metrics(df):
    df = df.copy()

    df["ctr"] = df["clicks"] / df["impressions"]
    df["cvr"] = df["conversions"] / df["clicks"].replace(0, 1)

    df["cpa"] = df["spend"] / df["conversions"].replace(0, 1)

    df["roas"] = df["revenue"] / df["spend"].replace(0, 1)

    return df
