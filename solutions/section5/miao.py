# ESERCIZIO 36

class Gatto:
    def __init__(self, nome: str, peso: float, colore_pelo: str):
        self.nome = nome
        self.peso = peso
        self.colore_pelo = colore_pelo

    def descriviti(self):
        print(f"{self.nome}: {self.colore_pelo} di {self.peso} kg")

# Istanziare 3 oggetti di classe Gatto
gatto1 = Gatto("Milo", 3.6, "rosso")
gatto2 = Gatto("Candy", 2.9, "bianco")
gatto3 = Gatto("Hoshi", 4.7, "grigio")

# Invocazione metodo tramite notazione puntata
gatto1.descriviti()
gatto2.descriviti()
gatto3.descriviti()