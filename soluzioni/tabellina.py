# Si scriva un programma che chieda all’utente di inserire un numero intero e ne 
# stampi la sua tabellina. La stampa della tabellina è, in questa soluzione, allineata.
# Si presuppone che l'utente inserisca un numero intero e compreso tra 1 e 9, estremi
# inclusi. Si gestiranno più avanti i casi in cui l'utente:
#   - inserisce un numero decimale o una stringa
#   - inserisce un numero intero minore di 1 o maggiore di 9.

numero = int(input("Inserisci un numero intero: "))
for i in range(1, 11):
    print(f"{numero} x {i:2d} = {numero*i:2d}")