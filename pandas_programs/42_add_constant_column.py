import pandas as pd
df=pd.read_csv('student.csv')
df['Academic_Year']='2026-27'
print(df)