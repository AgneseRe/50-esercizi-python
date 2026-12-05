# ESERCIZIO 15

somma = 0

scelta = input("Inserisci un numero ('fine' per terminare): ").strip().lower()

while scelta != "fine":
    somma += int(scelta)
    scelta = input("Inserisci un numero ('fine' per terminare): ").strip().lower()

print(f"La somma dei numeri inseriti è {somma}.")