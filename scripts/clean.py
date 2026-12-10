import pandas as pd
from config import RAW, CLEAN

def clean():

    df = pd.read_csv(RAW / "dataset.csv")

    before = len(df)

    df = df.dropna()
    df = df.drop_duplicates()

    df.columns = (
        df.columns
        .str.lower()
        .str.replace(" ", "_")
    )

    df["date"] = pd.to_datetime(df["date"])

    df["name"] = df["name"].str.strip()

    df.to_csv(
        CLEAN / "dataset_cleaned.csv",
        index=False
    )

    print(
        f"Removed {before - len(df)} records"
    )