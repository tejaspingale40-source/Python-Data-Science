# Plot records and cluster centres to inspect the groups.
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

X = [[1, 2], [1, 3], [2, 2], [8, 8], [9, 8], [8, 9]]
model = KMeans(n_clusters=2, random_state=42, n_init=10).fit(X)
labels = model.labels_
centres = model.cluster_centers_
plt.scatter([p[0] for p in X], [p[1] for p in X], c=labels)
plt.scatter(centres[:, 0], centres[:, 1], marker="X", s=180, label="Centres")
plt.title("K-Means Clustering")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.legend()
plt.show()