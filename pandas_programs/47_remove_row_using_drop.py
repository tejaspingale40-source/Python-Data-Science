
import pandas as pd
df=pd.read_csv('student.csv')
df=df.drop(index=0)
print(df)