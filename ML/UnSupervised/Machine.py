# Unsupervised Learning - Machine Anomaly Detection
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

# Machine sensor data
data = pd.DataFrame({
    'Vibration': [0.5, 0.6, 2.5, 0.4, 2.7],
    'Temperature': [75, 78, 95, 74, 98],
    'SoundLevel': [60, 62, 80, 58, 82]
}, index=['M1','M2','M3','M4','M5'])

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(data)

# Apply KMeans clustering (2 clusters: normal, faulty)
kmeans = KMeans(n_clusters=2, random_state=42)
kmeans.fit(X_scaled)

# Cluster labels
labels = kmeans.labels_
print("Cluster labels:", labels)

# Cluster centers (original scale)
centers = scaler.inverse_transform(kmeans.cluster_centers_)
print("Cluster centers (original units):")
print(pd.DataFrame(centers, columns=data.columns))

# Assign new machine data
new_machine = [[0.55, 76, 61]]
new_machine_scaled = scaler.transform(new_machine)
new_cluster = kmeans.predict(new_machine_scaled)
print("New machine belongs to cluster:", new_cluster[0])

# Optional: PCA visualization
pca = PCA(n_components=2)
proj = pca.fit_transform(X_scaled)
plt.scatter(proj[:,0], proj[:,1], c=labels)
for i, txt in enumerate(data.index):
    plt.annotate(txt, (proj[i,0], proj[i,1]))
plt.title("Machine Operation Clusters (PCA projection)")
plt.show()
