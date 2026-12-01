# ESERCIZIO 41 - incapsulamento classico con metodi get e set

class Termostato:
    def __init__(self, temperatura: float = 20.0, umidita: float = 50.0):
        self.set_temperatura(temperatura)
        self.set_umidita(umidita)
    
    def __str__(self):
        return (
            f"Temperatura: {self.temperatura:.1f} °C | "
            f"Umidità: {self.umidita:.1f} %"
        )
    
    def get_temperatura(self):
        return self._temperatura
    
    def set_temperatura(self, nuova_temperatura: float):
        if 5 <= nuova_temperatura <= 35:
            self._temperatura = nuova_temperatura
        else:
            print("Temperatura NON valida. Deve essere compresa tra 5 e 35.")

    def get_umidita(self):
        return self._umidita
    
    def set_umidita(self, nuova_umidita: float):
        if 0 <= nuova_umidita <= 100:
            self._umidita = nuova_umidita
        else:
            print("Umidità NON valida. Deve essere compresa tra 0 e 100.")

# Test
t = Termostato()
print(f"Stato iniziale: {t}")

t.set_temperatura(22.5)
t.set_umidita(55.0)
print(f"Stato aggiornato: {t}")

print(f"\nLettura temperatura: {t.get_temperatura()} °C")
print(f"Lettura umidità: {t.get_umidita()} %\n")

t.set_temperatura(40)
t.set_umidita(110)
print(f"\nStato finale: {t}")