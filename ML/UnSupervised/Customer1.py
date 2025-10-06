# Unsupervised Learning - Customer Segmentation
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

# Data
data = pd.DataFrame({
    'Age': [22, 35, 28, 50, 40, 25],
    'OnlineActivity': [15, 8, 12, 3, 5, 14],
    'PurchaseFrequency': [5, 2, 4, 1, 2, 5]
}, index=['C1','C2','C3','C4','C5','C6'])

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(data)

# Apply KMeans clustering (3 clusters)
kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(X_scaled)

# Cluster labels
labels = kmeans.labels_
print("Cluster labels:", labels)

# Cluster centers (original scale)
centers = scaler.inverse_transform(kmeans.cluster_centers_)
print("Cluster centers (original units):")
print(pd.DataFrame(centers, columns=data.columns))

# Assign a new customer
new_customer = [[30, 10, 3]]
new_customer_scaled = scaler.transform(new_customer)
new_cluster = kmeans.predict(new_customer_scaled)
print("New customer belongs to cluster:", new_cluster[0])

# Optional visualization
pca = PCA(n_components=2)
proj = pca.fit_transform(X_scaled)
plt.scatter(proj[:,0], proj[:,1], c=labels)
for i, txt in enumerate(data.index):
    plt.annotate(txt, (proj[i,0], proj[i,1]))
plt.title("Customer Segments (PCA projection)")
plt.show()
