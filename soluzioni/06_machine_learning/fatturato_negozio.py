# ESERCIZIO 46

import numpy as np

from sklearn.linear_model import LinearRegression

features = ["numero clienti", "percentuale sconto", "spesa pubblicitaria"]

# Dataset (fatturato giornaliero dipendente da features)
X = np.array([
    [20,  5,  50],
    [25, 10,  60],
    [30,  5,  80],
    [35, 15,  70],
    [40, 10, 100]
])

y = np.array([1200, 1500, 1800, 1900, 2400])

# Inizializzazione e addestramento modello
modello = LinearRegression()
modello.fit(X, y)

print("*** PARAMETRI MODELLO ***")
print("Coefficiente angolare")
for (feature, coeff) in zip(features, modello.coef_):
    print(f"\t{feature}: {coeff:.2f}")
print(f"Intercetta: {modello.intercept_:.2f}")

# Previsione su nuovo dato
# 75 clienti, 12% di sconto e 160 euro di pubblicità
nuovi_dati = np.array([[75, 12, 160]])
fatturato_previsto = modello.predict(nuovi_dati)

print(f"\n*** PREVISIONE SU NUOVO DATO ***")
print(f"Fatturato previsto: € {fatturato_previsto[0]:.2f}")