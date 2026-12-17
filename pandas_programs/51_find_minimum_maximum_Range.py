import pandas as pd
df=pd.read_csv('sales_data.csv')
minimum=df["UnitPrice"].min()
Maximum=df["UnitPrice"].max()
print("Minimum: ",minimum)
print("Maximum: ",Maximum)
print("Price range: ",Maximum-minimum)