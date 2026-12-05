# ESERCIZIO 38

class Automobile:
    def __init__(self, marca, modello, chilometri):
        self.marca = marca
        self.modello = modello
        self.chilometri = chilometri

    def __str__(self):
        return f"{self.marca} {self.modello} con {self.chilometri:.2f} km"
    
    def chilometri_maggiori(self, chilometri_max):
        if self.chilometri > chilometri_max:
            print(f"Percorsi più di {chilometri_max} km.")
        else:
            print(f"Percorsi meno di {chilometri_max} km.")

# Richiesta dati all'utente
marca_utente = input("Marca: ").strip().title()
modello_utente = input("Modello: ").strip().title()
chilometri_utente = float(input("Km: ").strip())

# Creazione oggetto a partire da dati utente
automobile = Automobile(marca_utente, modello_utente, chilometri_utente)

# Stampa oggetto
print(automobile)

# Invocazione del metodo 'chilometri_maggiori'
automobile.chilometri_maggiori(100_000)