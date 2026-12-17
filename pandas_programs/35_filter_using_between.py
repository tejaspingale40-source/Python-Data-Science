import pandas as pd
df=pd.read_csv('student.csv')
result=df[df['Age'].between(19,22)]
print(result)