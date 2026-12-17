import pandas as pd
df=pd.read_csv('sales_data.csv')
print("Mean Quantity:",df["Quantity"].mean())
print("Median Quantity:",df["Quantity"].median())
print("Mode Quantity:",df["Quantity"].mode().tolist())