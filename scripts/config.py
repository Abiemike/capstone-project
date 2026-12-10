from pathlib import Path

ROOT = Path(r"D:\Data Science Resources\Capstone Project Model Building and Deployment")

RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "cleaned"
LOGS = ROOT / "logs"

SERVER = "localhost\\SQLEXPRESS"
DATABASE = "CustomerAnalytics"

CONNECTION_STRING = (
    "DRIVER={SQL Server};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    "Trusted_Connection=yes;"
)