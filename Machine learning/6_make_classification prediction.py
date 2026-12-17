import pandas as pd 
from sklearn.linear_model import LogisticRegression

df=pd.read_csv("student_performance.csv")
X=df[["StudyHours","Attendance","PreviousScore"]]
y=df["Result"]
model=LogisticRegression(max_iter=1000)
model.fit(X,y)
new_students=[[2.0,65,50],[5.0,85,72],[6.6,92,82]]
print("Predictions: ",model.predict(new_students))