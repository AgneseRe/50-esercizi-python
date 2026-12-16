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
target_names, feature_names = wine.target_names, wine.feature_names

print(f"X.shape: {X.shape}")
print(f"y.shape: {y.shape}")
print(f"Classi: {target_names}")
print(f"Features: {feature_names}")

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

print("\n*** RISULTATI MODELLO KNN ***")
print(f"Accuracy: {accuracy_knn:.4f}")

# 6. Inizializzazione e addestramento modello Decision Tree
tree = DecisionTreeClassifier(criterion="gini", random_state=42)
tree.fit(X_train, y_train)

# 7. Predizione su test set e valutazione Decision Tree
y_pred_tree = tree.predict(X_test)

accuracy_tree = accuracy_score(y_test, y_pred_tree)

print("\n*** RISULTATI MODELLO DECISION TREE***")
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
    xticklabels=target_names, 
    yticklabels=target_names, 
    ax=axes[0]
)

axes[0].set_title("Confusion Matrix - KNN")
axes[0].set_xlabel("Predicted")
axes[0].set_ylabel("Actual")

sns.heatmap(
    cm_tree, 
    annot=True, 
    fmt="d", 
    cmap="Oranges",
    xticklabels=target_names,
    yticklabels=target_names,
    ax=axes[1]
)

axes[1].set_title("Confusion Matrix - Decision Tree")
axes[1].set_xlabel("Predicted")
axes[1].set_ylabel("Actual")

plt.tight_layout()

plt.savefig(
    "../../assets/results/classificazione_vini_confusion_matrix.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()