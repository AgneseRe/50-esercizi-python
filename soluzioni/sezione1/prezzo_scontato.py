# ESERCIZIO 4

PERC_SCONTO = 0.20

numero_smartphone = int(input("Numero smartphone: "))
prezzo = float(input("Prezzo singolo smartphone: "))

prezzo_totale = prezzo * numero_smartphone
prezzo_scontato = prezzo_totale - prezzo_totale * PERC_SCONTO
# prezzo_scontato = prezzo_totale * (1 - PERC_SCONTO)

print(f"Prezzo totale: € {prezzo_totale:.2f}")
print(f"Prezzo scontato: € {prezzo_scontato:.2f}")