# Unsupervised Learning Example - Customer Segmentation
import numpy as np
from sklearn.cluster import KMeans

# Input features: [frequency, avg balance, spending habits]
X = np.array([
    [5, 2000, 300],   # Customer 1
    [10, 5000, 800],  # Customer 2
    [3, 1000, 100],   # Customer 3
    [12, 7000, 1000], # Customer 4
    [9, 4500, 700],   # Customer 6
    [4, 1500, 200],   # Customer 5
    
])

# Apply KMeans clustering
kmeans = KMeans(n_clusters=2, random_state=0).fit(X)

# Cluster labels assigned to customers
print("Cluster labels:", kmeans.labels_)

# Predict cluster for a new customer
new_customer = np.array([[8, 4000, 600]])
cluster = kmeans.predict(new_customer)

print("New customer belongs to Cluster:", cluster[0])
