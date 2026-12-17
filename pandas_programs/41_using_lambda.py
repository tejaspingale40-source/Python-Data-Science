
import pandas as pd
df=pd.read_csv('student.csv')
df['Result']=df['marks'].apply(lambda marks:'Pass'if marks>=60 else 'fail')
print(df)