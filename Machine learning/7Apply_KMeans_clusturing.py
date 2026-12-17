from sklearn.cluster import KMeans

customer_data=[[20,2000],[22,22000],[25,2500],
               [45,7000],[48,7200],[50,7500]]

model=KMeans(n_clusters=2, random_state=42,n_init=10)
model.fit(customer_data)
print("Cluster labels:",model.labels_)
print("Cluster center:")
print(model.cluster_centers_)