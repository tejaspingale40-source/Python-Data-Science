import pandas as pd 
name=pd.Series(['Amit',"Neha"],index=[1,2])
marks=pd.Series([78,92],index=[1,2])
df=pd.DataFrame({'Name':name,'Marks':marks})
print(df)