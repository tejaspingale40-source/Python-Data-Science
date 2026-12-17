

import pandas as pd
df=pd.read_csv('student.csv')
department=input('Enter Department: ')

print(df[df['Department'].str.lower()==department.lower()])