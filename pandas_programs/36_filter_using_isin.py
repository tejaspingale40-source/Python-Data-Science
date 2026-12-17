import pandas as pd
df=pd.read_csv('student.csv')
result=df[df['Department'].isin(['Art','Commerce'])]
print(result)