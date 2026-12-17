import pandas as pd
a=pd.Series([10,20,30], index=['a','b','c'])
b=pd.Series([1,2,3], index=['a','b','c'])
print(a+b)