# ESERCIZIO 41 - versione base

class Termostato:
    def __init__(self, temperatura: float, umidita: float):
        self.temperatura = temperatura
        self.umidita = umidita

    def __str__(self):
        return (
            f"Temperatura: {self.temperatura:.1f} °C | "
            f"Umidità: {self.umidita:.1f}%"
        )

t = Termostato(-7, 30)
print(f"Stato iniziale: {t}")
t.temperatura = 100
t.umidita = 120
print(f"Stato finale: {t}")