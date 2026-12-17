import pandas as pd 

df=pd.read_csv("student_performance.csv")
print("1. problem: predict a students result")
print("2. Data collection : student_performanace.csv")
print("\n3. Explore the data:")
print(df.head())
print("\n4. Features (inputs): StudyHouurse , Attendance, preaviouseScore")
print("5. target (Otput):Result")
print("6. model rraining and evaluation are demonstarted in later programs.")