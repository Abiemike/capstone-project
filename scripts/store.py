import pandas as pd
from config import RAW, CLEAN

def store():

    df = pd.read_csv(RAW / "dataset.csv")

    df.to_csv(
        CLEAN / "dataset_storage.csv",
        index=False
    )

    print(f"Stored {len(df)} rows")