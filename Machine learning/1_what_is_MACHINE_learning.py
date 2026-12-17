from sklearn.linear_model import LinearRegression

study_hours=[[1],[2],[3],[4],[5],[6]]
marks=[35,43,50,58,67,75]

model=LinearRegression()
model.fit(study_hours,marks)
prediction=model.predict([[7]])
print("prediction for 7 hours study:",round(prediction[0],2))
