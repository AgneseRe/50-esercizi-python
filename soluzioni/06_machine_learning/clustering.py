# ESERCIZIO 50 - CLUSTERING CON K-MEANS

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

# 3. Inizializzazione e addestramento K-Means
model = KMeans(n_clusters=K, random_state=42, n_init=10)
model.fit(X_scaled)

# 4. Assegnazione osservazioni ai cluster
labels = model.labels_

print("\nNumero di osservazioni per cluster:")
for i in range(K):
    count = np.sum(labels == i)
    print(f"Cluster {i}: {count} osservazioni")

# 5. Estrazione centroidi
centroids = model.cluster_centers_

# 6. Visualizzazione cluster
plt.figure(figsize=(9, 6))

colors = ["royalblue", "darkorange", "seagreen"]

for i in range(K):
    cluster_points = X_scaled[labels == i]
    plt.scatter(
        cluster_points[:, 0],
        cluster_points[:, 1],
        color=colors[i],
        label=f"Cluster {i}",
        s=55,
        alpha=0.75,
        edgecolors="white",
        linewidths=0.5
    )

# 7. Visualizzazione centroidi
plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    marker="X",
    s=220,
    color="red",
    edgecolors="black",
    linewidths=1,
    label="Centroidi",
    zorder=5
)

plt.title("Clustering K-Means", fontsize=15, fontweight="bold")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")

plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    "../../assets/results/clustering_kmeans.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()