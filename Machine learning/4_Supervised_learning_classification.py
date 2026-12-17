from sklearn.neighbors import KNeighborsClassifier

X=[[1],[2],[3],[4],[5],[6]]
y=["Fail","Fail","Pass","Pass","Pass","Pass"]
model =KNeighborsClassifier(n_neighbors=3)
model.fit(X,y)
print("Predicted Result for 2.5 study hours:",model.predict([[2.5]])[0])