# ESERCIZIO 50

import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

K = 3

# 1. Generazione del dataset
X, y = make_blobs(n_samples=300, centers=3, n_features=2, random_state=42)
print(f"X.shape: {X.shape}")
print(f"y.shape: {y.shape}")

# 2. Standardizzazione features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 3. Inizializzazione e addestramento modello K-Means
model = KMeans(n_clusters=K, random_state=42, n_init=10)
model.fit(X_scaled)

# 4. Assegnazione osservazioni ai cluster
labels = model.labels_

print("\nCluster individuati:")
print(np.unique(labels, return_counts=True))

# 5. Visualizzazione cluster e centroidi
plt.figure(figsize=(8, 5))

plt.scatter(
    X_scaled[:, 0],
    X_scaled[:, 1],
    c=labels,
    cmap="Set2",
    s=65,
    alpha=0.75,
    edgecolors="white",
    linewidths=0.6
)

centroids = model.cluster_centers_

plt.scatter(
    centroids[:, 0], 
    centroids[:, 1], 
    marker="X", 
    s=50, 
    c="red", 
    label="Centroidi"
)

plt.title("Clustering K-Means")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.legend()

plt.tight_layout()
plt.show()