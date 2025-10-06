# Import libraries
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# Sample dataset (for demonstration)
data = {
    'Age': [25, 30, 45, 50, 35, 60],
    'BMI': [22, 25, 28, 30, 24, 27],
    'BloodPressure': [110, 120, 135, 145, 125, 140],
    'Cholesterol': [180, 190, 220, 240, 200, 230]
}

df = pd.DataFrame(data)
print(df)

# Standardize the features
scaler = StandardScaler()

scaled_data = scaler.fit_transform(df)
print(scaled_data)

# Apply KMeans clustering
kmeans = KMeans(n_clusters=2, random_state=42)
clusters = kmeans.fit_predict(scaled_data)
df['Cluster'] = clusters

print("Clustered Patient Data:")
print(df)

# Optional: PCA for 2D visualization
pca = PCA(n_components=2)
pca_result = pca.fit_transform(scaled_data)
df['PCA1'] = pca_result[:,0]
df['PCA2'] = pca_result[:,1]

# Plot clusters
plt.figure(figsize=(8,5))
for cluster in df['Cluster'].unique():
    subset = df[df['Cluster'] == cluster]
    plt.scatter(subset['PCA1'], subset['PCA2'], label=f'Cluster {cluster}')
plt.xlabel('PCA1')
plt.ylabel('PCA2')
plt.title('Patient Clusters')
plt.legend()
plt.show()
