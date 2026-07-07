import pandas as pd

df = pd.read_excel("portfolio.xlsx")

print(df)
print("Rows:", len(df))
print("Columns:", df.columns.tolist())

import pandas as pd

try:
    df = pd.read_excel("portfolio.xlsx", engine="openpyxl")
    print(df)
except Exception as e:
    print("Error:", e)