import pandas as pd 

df=pd.read_csv("student_performance.csv")
x=df[["StudyHours","Attendance","PreviousScore"]]
y=df["Result"]
print("\n Feature data (x): ")
print(x.head())
print("\nTarget data (y): ")
print(y.head())