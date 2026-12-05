# ESERCIZIO 40 - ereditarietà

class Veicolo:
    def __init__(self, marca: str, modello: str):
        self.marca = marca
        self.modello = modello

    def __str__(self):
        return f"Veicolo: {self.marca} {self.modello}"

class Camion(Veicolo):
    def __init__(self, marca: str, modello: str, tipo_trasporto: str):
        super().__init__(marca, modello)
        self.tipo_trasporto = tipo_trasporto

    def __str__(self):
        return (f"Camion: {self.marca} {self.modello}\n"
                f"Tipo di trasporto: {self.tipo_trasporto}")

class Moto(Veicolo):
    def __init__(self, marca: str, modello: str, bauletto: bool):
        super().__init__(marca, modello)
        self.bauletto = bauletto

    def __str__(self):
        return (f"Moto: {self.marca} {self.modello}\n"
                f"Ha bauletto: {'SI' if self.bauletto else 'NO'}")


# Creazione degli oggetti
v1 = Veicolo("Fiat", "Panda")
c1 = Camion("Iveco", "Stralis", "Alimenti")
m1 = Moto("Yamaha", "MT-03", True)

# Visualizzazione delle descrizioni
print(v1)
print("-"*20)
print(c1)
print("-"*20)
print(m1)