# ESERCIZIO 48

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (accuracy_score, confusion_matrix)

def stampa_osservazioni(target_names, y):
    classes, counts = np.unique(y, return_counts=True)
    for class_id, count in zip(classes, counts):
        print(f"\t{target_names[class_id]:10s} -> {count}")

TEST_SIZE = 0.20
K = 5

# 1. Caricamento del dataset (features e target)
iris = load_iris()
X, y = iris.data, iris.target
target_names, feature_names = iris.target_names, iris.feature_names

print(f"X.shape: {X.shape}")
print(f"y.shape: {y.shape}")
print(f"Classi: {target_names}")
print(f"Features: {feature_names}")

print("\n*** DATASET ORIGINALE ***")
print(f"{X.shape[0]} osservazioni")
stampa_osservazioni(target_names, y)

# 2. Suddivisione in training set e test set
X_train, X_test, y_train, y_test = train_test_split(X, y, 
    test_size=TEST_SIZE, random_state=42, stratify=y)

print("\n*** TRAINING SET ***")
print(f"{X_train.shape[0]} osservazioni")
stampa_osservazioni(target_names, y_train)

print("\n*** TEST SET ***")
print(f"{X_test.shape[0]} osservazioni")
stampa_osservazioni(target_names, y_test)

# 3. Standardizzazione features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 4. Inizializzazione e addestramento modello KNN
model = KNeighborsClassifier(n_neighbors=K)
model.fit(X_train, y_train)

# 5. Predizione su test set
y_pred = model.predict(X_test)

# 6. Valutazione modello
accuracy = accuracy_score(y_test, y_pred)

print("\n*** RISULTATI MODELLO KNN ***")
print(f"Accuracy: {accuracy:.4f}")

# 7. Visualizzazione matrice di confusione
cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(7, 5))
sns.heatmap(
    cm, 
    annot=True, 
    fmt="d", 
    cmap="Blues",
    xticklabels=target_names, 
    yticklabels=target_names
)

plt.title("Confusion Matrix - KNN")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.tight_layout()

# Avviare script da cartella '06_machine_learning' per evitare FileNotFoundError
# Situazione risolvibile in modo sicuro mediante utilizzo modulo pathlib
plt.savefig(
    "../../assets/results/classificazione_iris_confusion_matrix.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()