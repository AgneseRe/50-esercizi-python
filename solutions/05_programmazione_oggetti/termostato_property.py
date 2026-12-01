# ESERCIZIO 42 - incapsulamento con @property e setter

class Termostato:
    def __init__(self, temperatura: float = 20.0, umidita: float = 50.0):
        self.temperatura = temperatura
        self.umidita = umidita
    
    def __str__(self):
        return (
            f"Temperatura: {self.temperatura:.1f} °C | "
            f"Umidità: {self.umidita:.1f} % | "
            f"Stato: {self.stato_comfort}"
        )
    
    @property
    def temperatura(self):
        return self._temperatura
    
    @temperatura.setter
    def temperatura(self, nuova_temperatura: float):
        if 5 <= nuova_temperatura <= 35:
            self._temperatura = nuova_temperatura
        else:
            print("Temperatura NON valida. Deve essere compresa tra 5 e 35.")

    @property
    def umidita(self):
        return self._umidita
    
    @umidita.setter
    def umidita(self, nuova_umidita: float):
        if 0 <= nuova_umidita <= 100:
            self._umidita = nuova_umidita
        else:
            print("Umidità NON valida. Deve essere compresa tra 0 e 100.")

    @property
    def stato_comfort(self) :
        if 19.0 <= self.temperatura <= 23.0 and 40.0 <= self.umidita <= 60.0:
            return "Confortevole"
        return "Da regolare"

# Test
t = Termostato()
print(f"Stato iniziale: {t}")

t.temperatura = 22.5
t.umidita = 55.0
print(f"Stato aggiornato: {t}")

print(f"\nLettura temperatura: {t.temperatura} °C")
print(f"Lettura umidità: {t.umidita} %\n")

t.temperatura = 40
t.umidita = 110
print(f"\nStato finale: {t}")