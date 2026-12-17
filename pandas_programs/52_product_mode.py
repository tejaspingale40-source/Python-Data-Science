import pandas as pd
df=pd.read_csv('sales_data.csv')
print("Most commen product(s):",df["Product".mode().tolist()])
print("\n Product order counts: ")
print(df["product"].value_counts)