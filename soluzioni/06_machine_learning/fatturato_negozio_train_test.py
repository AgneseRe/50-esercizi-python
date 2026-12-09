# ESERCIZIO 47

import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

TEST_SIZE = 0.20

features = ["numero clienti", "percentuale sconto", "spesa pubblicitaria"]

# Dataset (fatturato giornaliero dipendente da features)
X = np.array([
    [20,  5,  50],
    [25, 10,  60],
    [30,  5,  80],
    [35, 15,  70],
    [40, 10, 100],
    [45, 20,  90],
    [50, 10, 120],
    [55, 15, 130],
    [60,  5, 150],
    [65, 20, 140],
    [70, 10, 170],
    [80, 15, 180],
    [85, 10, 200],
    [90, 20, 190],
    [100, 15, 220]
])

y = np.array([
    1200, 1500, 1800, 1900, 2400,
    2500, 2900, 3200, 3500, 3600,
    4100, 4500, 4800, 5100, 5700
])

# Divisione training e test set
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=TEST_SIZE, random_state=42)

print("*** DIMENSIONI DATASET ***")
print(f"Training set: {X_train.shape[0]} osservazioni")
print(f"Test set: {X_test.shape[0]} osservazioni")

# Inizializzazione e addestramento modello
modello = LinearRegression()
modello.fit(X_train, y_train)   # su dati di TRAINING

print("\n*** PARAMETRI MODELLO ***")
print("Coefficiente angolare")
for (feature, coeff) in zip(features, modello.coef_):
    print(f"\t{feature}: {coeff:.2f}")
print(f"Intercetta: {modello.intercept_:.2f}")

# Predizioni training e test set
y_train_pred = modello.predict(X_train)
y_test_pred = modello.predict(X_test)

# Valutazione modello
mse_train = mean_squared_error(y_train, y_train_pred)
mse_test = mean_squared_error(y_test, y_test_pred)

rmse_train = np.sqrt(mse_train)
rmse_test = np.sqrt(mse_test)

print("\n*** VALUTAZIONE DEL MODELLO ***")
print(f"{'Training':15s}MSE {mse_train:.2f}, RMSE {rmse_train:.2f}")
print(f"{'Test':15s}MSE {mse_test:.2f}, RMSE {rmse_test:.2f}")