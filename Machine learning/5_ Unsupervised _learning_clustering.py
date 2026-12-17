# Unsupervised learning finds patterns in data without target labels.
from sklearn.cluster import KMeans

X = [[1, 30], [2, 35], [3, 40], [7, 75], [8, 80], [9, 85]]
model = KMeans(n_clusters=2, random_state=42, n_init=10) # n_clusters=2: Tells the algorithm to divide the data into 2 groups.
# random_state=42: Locks in the random number generator. K-Means starts by guessing random center points; setting this to a fixed number (42
# is a common coding convention) ensures you get the exact same result every time you run the code.
# n_init=10: Instructs the algorithm to run 10 times with different random starting points and keep the best grouping.

model.fit(X)
# Trains the model on your data X. During this step, the algorithm calculates the distances between your data points, finds the best center
# points for the two groups, and assigns every point to its nearest group.

print("Cluster assigned to each record:", model.labels_)
print("Cluster centres:")
print(model.cluster_centers_)