

import pandas as pd
df=pd.read_csv('student.csv')
result=df[(df['Marks']>=90 ) | (df['Department']=='Commerce')]
print(result)