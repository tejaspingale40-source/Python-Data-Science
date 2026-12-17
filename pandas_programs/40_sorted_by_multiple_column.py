import pandas as pd
df=pd.read_csv('student.csv')
print(df.sort_values(by=['Department','Marks'],ascending=[True,True]))