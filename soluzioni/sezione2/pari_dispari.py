# ESERCIZIO 11

numero = int(input("Inserisci un numero intero (>= 0): "))

if numero >= 0:
    print(f"Hai inserito il numero {numero}")
    if numero % 2 == 0:
        print("É un numero PARI")
    else:
        print("É un numero DISPARI")
else:
    print("Numero NON valido\nDevi inserire un numero (>= 0)")