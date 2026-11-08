# ESERCIZIO 10

eta = int(input("Inserisci la tua età: "))

if 0 <= eta <= 17:
    print("Junior")
elif eta <= 35:
    print("Young Adult")
elif eta <= 59:
    print("Adult")
else:
    print("Senior")