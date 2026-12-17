import pandas as pd
data={'Name':['Amit','Neha','Ravi'],'Marks':[78,92,85]}
df=pd.DataFrame(data)
df.to_csv("created_students.csv",index=False)
print('Saved created_student.csv')