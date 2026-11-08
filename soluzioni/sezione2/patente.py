# ESERCIZIO 8
#   - con controllo extra su validità età inserita

eta = int(input("Inserisci la tua età: "))

if eta >= 0:
    # se età valida, faccio controllo se maggiorenne o meno
    if eta >= 18:
        print("Puoi prendere la patente!")
    else:
        print("NON puoi prendere la patente.\nAlmeno 18 anni.") # \n per andare a capo
else:
    # altrimenti, se età NON valida
    print("Hai inserito un'età NON valida. Deve essere maggiore o uguale di 0.")