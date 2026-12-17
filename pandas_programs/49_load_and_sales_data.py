import pandas as pd
df=pd.read_csv('sales_data.csv')
print("First records")
print(df.head())
print("\n Dataset dimension (row ,columns): ",df.shape)
print("\ncolumn names : ",list(df.columns))

####  describe() 
print(df.describe())