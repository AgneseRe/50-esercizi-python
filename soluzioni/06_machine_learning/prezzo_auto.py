# ESERCIZIO 45

import numpy as np

from sklearn.linear_model import LinearRegression

# Dataset
X = np.array([[10000], [30000], [50000], [70000], [90000]])
y = np.array([25000, 22000, 19000, 16000, 13000])

# Inizializzazione modello
modello = LinearRegression()

# Addestramento
modello.fit(X, y)

print("*** PARAMETRI MODELLO ***")
print(f"Coefficiente angolare: {modello.coef_[0]:.2f}")
print(f"Intercetta: {modello.intercept_:.2f}")

# Previsione su nuovo dato
nuovo_km = np.array([[60000]])
prezzo_previsto = modello.predict(nuovo_km)

print(f"\n*** PREVISIONE SU NUOVO DATO ***")
print(f"Nuovo chilometraggio: {nuovo_km[0, 0]} km")
print(f"Prezzo previsto: € {prezzo_previsto[0]:.2f}")