import pandas as pd
df=pd.read_csv('student.csv')
text=input('Enter Part of Name:')
result=df[df['Name'].str.contains(text,case=False)]
print(result)