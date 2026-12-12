# ESERCIZIO 49

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

from sklearn.metrics import (accuracy_score, confusion_matrix)

TEST_SIZE = 0.20
K = 5

# 1. Caricamento del dataset (features e target)
wine = load_wine()
X, y = wine.data, wine.target

print(f"X.shape: {X.shape}")
print(f"y.shape: {y.shape}")
print(f"Classi: {wine.target_names}")
print(f"Features: {wine.feature_names}")

# 2. Suddivisione in training set e test set
X_train, X_test, y_train, y_test = train_test_split(X, y,
    test_size=TEST_SIZE, random_state=42, stratify=y)

print(f"\nTraining set: {X_train.shape[0]} osservazioni")
print(f"Test set: {X_test.shape[0]} osservazioni")

# 3. Standardizzazione features KNN
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 4. Inizializzazione e addestramento modello KNN
knn = KNeighborsClassifier(n_neighbors=K)
knn.fit(X_train_scaled, y_train)

# 5. Predizione su test set e valutazione KNN
y_pred_knn = knn.predict(X_test_scaled)

accuracy_knn = accuracy_score(y_test, y_pred_knn)

print("\nRISULTATI MODELLO KNN")
print("-" * 30)
print(f"Accuracy: {accuracy_knn:.4f}")

# 6. Inizializzazione e addestramento modello Decision Tree
tree = DecisionTreeClassifier(random_state=42)
tree.fit(X_train, y_train)

# 7. Predizione su test set e valutazione Decision Tree
y_pred_tree = tree.predict(X_test)

accuracy_tree = accuracy_score(y_test, y_pred_tree)

print("\nRISULTATI MODELLO DECISION TREE")
print("-" * 30)
print(f"Accuracy: {accuracy_tree:.4f}")

# 8. Visualizzazione matrice di confusione
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

cm_knn = confusion_matrix(y_test, y_pred_knn)
cm_tree = confusion_matrix(y_test, y_pred_tree)

sns.heatmap(
    cm_knn, 
    annot=True, 
    fmt="d", 
    cmap="Blues",
    xticklabels=wine.target_names, 
    yticklabels=wine.target_names, 
    ax=axes[0]
)

axes[0].set_title("KNN")
axes[0].set_xlabel("Predicted")
axes[0].set_ylabel("Actual")

sns.heatmap(
    cm_tree, 
    annot=True, 
    fmt="d", 
    cmap="Purples",
    xticklabels=wine.target_names,
    yticklabels=wine.target_names,
    ax=axes[1]
)

axes[1].set_title("Decision Tree")
axes[1].set_xlabel("Predicted")
axes[1].set_ylabel("Actual")

plt.tight_layout()
plt.show()

# 9. Confronto prestazioni modelli
print("\nCONFRONTO MODELLI")
print("-" * 30)
print(f"KNN:           {accuracy_knn:.4f}")
print(f"Decision Tree: {accuracy_tree:.4f}")