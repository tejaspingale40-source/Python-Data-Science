import pandas as pd
df=pd.read_csv('student.csv')
print(df.sort_values(by='Marks',ascending=False))