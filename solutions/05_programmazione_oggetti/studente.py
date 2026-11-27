# ESERCIZIO 37

class Studente:
    def __init__(self, nome, cognome, matricola):
        self.nome = nome
        self.cognome = cognome
        self.matricola = matricola
        self.is_laureato = False

    def descriviti(self):
        # utilizzo operatore ternario per stampare 'laureato' o 'non laureato'
        return f"{self.matricola} {self.nome} {self.cognome} ({'laureato' if self.is_laureato else 'non laureato'})"
    
    def si_laurea(self):
        self.is_laureato = True

studente = Studente("Guido", "Rossi", "S123456")

print("=== PRIMA DI LAUREARSI ===")
print(studente.descriviti())

studente.si_laurea()

print("\n=== DOPO LA LAUREA ===")
print(studente.descriviti())