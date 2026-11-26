from sklearn.linear_model import LinearRegression

# Chilometri percorsi
X = [[10000], [30000], [50000], [70000], [90000]]

# Prezzi delle auto in euro
y = [25000, 22000, 19000, 16000, 13000]

# Creazione del modello
modello = LinearRegression()

# Addestramento
modello.fit(X, y)

# Prevedere il prezzo di un'automobile con 60000 km
prezzo = modello.predict([[60000]])

print(f"Prezzo previsto: € {prezzo[0]:.2f}")