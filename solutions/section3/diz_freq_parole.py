# ESERCIZIO 27

frase = "ciao mondo CIAO python MonDO Python"

frequenze = {}

parole = frase.split(" ") # ritorna una lista di parole

for parola in parole:
    parola_min = parola.lower()
    frequenze[parola_min] = frequenze.get(parola_min, 0) + 1

print("=== FREQUENZA PAROLE ===")
print(frequenze)