import pandas as pd
import csv
df = pd.read_csv("C:/Users/glenk/Desktop/new.csv")
df.columns = df.columns.str.strip()
#print(df["Series_Reference"])
#print(df.columns)
#print(df[["Series_Reference","Period", "Type" ]])
#print(df.iloc[0:11])
filtered = df[df["Data_Value"]>= 50]
print(filtered)