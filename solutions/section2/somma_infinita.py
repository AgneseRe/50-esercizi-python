# ESERCIZIO 15

somma = 0

scelta = ""
while scelta != "fine":
    scelta = input("Inserisci un numero oppure 'fine': ")
    if scelta != "fine":
        somma += int(scelta)

print(f"La somma dei numeri inseriti è {somma}.")