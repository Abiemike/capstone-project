import pandas as pd
from config import CLEAN

def validate():

    df = pd.read_csv(
        CLEAN / "dataset_enriched.csv",
        parse_dates=["date"]
    )

    checks = {

        "Missing Values":
        df.isnull().sum().sum() == 0,

        "Unique Customer IDs":
        df["customerid"].is_unique,

        "No Duplicate Rows":
        not df.duplicated().any(),

        "Age Range":
        df["age"].between(18,100).all(),

        "Purchase Range":
        df["purchaseamount"].between(
            0.01,
            5000
        ).all()
    }

    failed = []

    for key, value in checks.items():

        if value:
            print(f"{key}: PASS")
        else:
            print(f"{key}: FAIL")
            failed.append(key)

    if failed:

        raise Exception(
            "Validation Failed: "
            + ",".join(failed)
        )