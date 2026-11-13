# ESERCIZIO 22

CITTA_CERCATA = "Roma"

citta = ("Roma", "Torino", "Milano", "Roma", "Roma", "Padova")

citta_utente = input("Inserisci una città: ").strip().title()
num_occorrenze = citta.count(citta_utente)
if num_occorrenze != 1:
    print(f"'{citta_utente}' compare {num_occorrenze} volte.")
else:   # esattamente 1 volta
    print(f"'{citta_utente}' compare {num_occorrenze} volta.")

indice_cercato = citta.index(CITTA_CERCATA)
print(f"Prima occorrenza '{CITTA_CERCATA}': {indice_cercato}")

# Stampare tutti gli indici in cui compare CITTA_CERCATA
print(f"=== TUTTI GLI INDICI IN CUI COMPARE '{CITTA_CERCATA}' ===")
for i in range(len(citta)):
    if citta[i] == CITTA_CERCATA:
        print(i)