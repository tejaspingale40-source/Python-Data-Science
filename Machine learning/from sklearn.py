from sklearn.neighbors Import KNeighborsClassifier

from sklearn.cluster Import KMeans

X [[1], [2], [3], [8], [9], [10]]

#Supervised: labels are supplied during training.

labels ["Low", "Low", "Low", "High", "High", "High"]

classifier KNeighborsClassifier(n_neighbors=3).fit(X, labels)

print("Supervised prediction for 4:", classifier.predict([[4]])[0])

#Unsupervised: no labels are supplied.

clusterer KMeans(n_clusters-2, random_state-42, n_init-10).fit(X)

14 print("Unsupervised cluster assignments:", clusterer.labels_)