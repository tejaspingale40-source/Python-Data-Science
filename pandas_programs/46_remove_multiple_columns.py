
import pandas as pd
df=pd.read_csv('student.csv')
df=df.drop(columns=['Marks','Department'])
print(df)