import pandas as pd
from sqlalchemy import create_engine
from config import CLEAN

def load():

    df = pd.read_csv(
        CLEAN / "dataset_enriched.csv"
    )

    engine = create_engine(
        "mssql+pyodbc://localhost\\SQLEXPRESS/"
        "CustomerAnalytics?"
        "driver=SQL+Server"
    )

    df.to_sql(
        "dataset_final",
        con=engine,
        if_exists="replace",
        index=False
    )

    print(
        f"{len(df)} rows loaded to SQL Server"
    )