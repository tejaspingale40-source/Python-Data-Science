
import pandas as pd
df=pd.read_csv('student.csv')
df['Bonus_Marks']=df['Marks']+5
print(df[["Name","Marks","Bonus_Marks"]])