# Unsupervised Learning - Market Segmentation
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Data
data = pd.DataFrame({
    'Price': [350000,250000,280000,200000,450000,180000],
    'Size': [2000,1500,1800,1200,2500,1000],
    'Location': [1,1,0,0,1,0],
    'Amenities':[5,3,4,2,6,1]
}, index=['H1','H2','H3','H4','H5','H6'])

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

# Assign a new house
new_house = [[230000, 1600, 1, 3]]
new_house_scaled = scaler.transform(new_house)
new_cluster = kmeans.predict(new_house_scaled)
print("New house belongs to cluster:", new_cluster[0])
