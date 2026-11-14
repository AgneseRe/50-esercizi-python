# ESERCIZIO 26

frase = "Python è un linguaggio di programmazione potente. " \
    "Permette di lavorare con liste, tuple, set e dizionari."

frequenze = {}

# calcolo frequenze
for carattere in frase:
    if carattere not in frequenze:
        frequenze[carattere] = 1
    else:
        frequenze[carattere] += 1
    # oppure soluzione più compatta con metodo .get()
    # frequenze[carattere] = frequenze.get(carattere, 0) + 1

# stampa frequenze
print("=== FREQUENZA CARATTERI ===")
for carattere, frequenza in frequenze.items():
    print(f"\t{repr(carattere)}\t{frequenza}")