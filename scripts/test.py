import pandas as pd

df = pd.read_csv(
    r"D:\Data Science Resources\Capstone Project Model Building and Deployment\Data\Raw\dataset.csv"
)
print(df.columns.tolist())