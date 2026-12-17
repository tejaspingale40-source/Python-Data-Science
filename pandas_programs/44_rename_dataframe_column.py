
import pandas as pd
df=pd.read_csv('student.csv')
df=df.rename(columns={'Name':'Student_Name','Marks':'Score'})
print(df)