# ESERCIZIO 45

import numpy as np
from matplotlib import pyplot as plt
from sklearn.linear_model import LinearRegression

# Dataset - feature e target
X = np.array([[10000], [30000], [50000], [70000], [90000]])
y = np.array([25000, 23000, 18000, 16000, 13000])

# Inizializzazione modello
modello = LinearRegression()

# Addestramento
modello.fit(X, y)

print("*** PARAMETRI MODELLO ***")
coeff, intercetta = modello.coef_[0], modello.intercept_
print(f"Coefficiente angolare: {coeff:.2f}")
print(f"Intercetta: {intercetta:.2f}")

# Previsione su nuovo dato
nuovo_km = np.array([[60000]])
prezzo_previsto = modello.predict(nuovo_km)

print(f"\n*** PREVISIONE SU NUOVO DATO ***")
print(f"Nuovo chilometraggio: {nuovo_km[0, 0]} km")
print(f"Prezzo previsto: € {prezzo_previsto[0]:.2f}")


# Punti retta di regressione dati i coefficienti
x_retta = np.linspace(X.min(), X.max(), 100)
y_retta = coeff * x_retta + intercetta

# Grafico
plt.figure(figsize=(10, 6))

plt.scatter(X[:, 0], y, color="blue", label="Dati reali")
plt.plot(x_retta, y_retta, color="red", label="Retta di regressione")

plt.xlabel("Chilometraggio (km)")
plt.ylabel("Prezzo (€)")
plt.title("Regressione lineare - Prezzo automobile")

plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.show()