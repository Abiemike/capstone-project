import pandas as pd
from config import CLEAN

def enrich():

    df = pd.read_csv(
        CLEAN / "dataset_cleaned.csv",
        parse_dates=["date"]
    )

    df["age_group"] = pd.cut(
        df["age"],
        bins=[0,18,35,50,100],
        labels=[
            "Teen",
            "Young Adult",
            "Adult",
            "Senior"
        ]
    )

    df["purchase_category"] = pd.cut(
        df["purchaseamount"],
        bins=[0,100,500,1000,5000],
        labels=[
            "Low",
            "Medium",
            "High",
            "VIP"
        ]
    )

    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["quarter"] = df["date"].dt.quarter

    df.to_csv(
        CLEAN / "dataset_enriched.csv",
        index=False
    )

    print("Enrichment completed")