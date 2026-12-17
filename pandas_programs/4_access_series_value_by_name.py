import pandas as pd
marks=pd.Series([78,85,92], index=['Amit','Neha','Ravi'])
print(marks.loc["Amit"],marks.loc["Ravi"])