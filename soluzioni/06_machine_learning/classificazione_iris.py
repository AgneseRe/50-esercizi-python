# ESERCIZIO 48

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split

from sklearn.metrics import (accuracy_score, confusion_matrix)

TEST_SIZE = 0.20
K = 5

# 1. Caricamento del dataset (features e target)
iris = load_iris()
X, y = iris.data, iris.target

print(f"X.shape: {X.shape}")
print(f"y.shape: {y.shape}")
print(f"Classi: {iris.target_names}")
print(f"Features: {iris.feature_names}")

# 2. Suddivisione in training set e test set
X_train, X_test, y_train, y_test = train_test_split(X, y, 
    test_size=TEST_SIZE, random_state=42, stratify=y)

print(f"\nTraining set: {X_train.shape[0]} osservazioni")
print(f"Test set: {X_test.shape[0]} osservazioni")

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

print("\nRISULTATI MODELLO KNN")
print("-" * 30)
print(f"Accuracy: {accuracy:.4f}")

# 7. Visualizzazione matrice di confusione
cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(7, 5))
sns.heatmap(
    cm, 
    annot=True, 
    fmt="d", 
    cmap="Blues",
    xticklabels=iris.target_names, 
    yticklabels=iris.target_names
)

plt.title("Confusion Matrix - KNN")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.tight_layout()
plt.show()