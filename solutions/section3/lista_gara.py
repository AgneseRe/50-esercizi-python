# ESERCIZIO 21

partecipanti = []

finito = False
while not finito:
    scelta = input("""
    (A) per aggiungere un partecipante;
    (S) per stampare lista di partecipanti;
    (U) per uscire dal menù\n
    Quale operazione vuoi eseguire? """).strip().upper()

    if scelta == "A":
        print("\033[32m\n=== NUOVO PARTECIPANTE ===\033[0m")
        nome = input("Nome: ").strip().title()
        cognome = input("Cognome: ").strip().title()
        eta = int(input("Età: ").strip())
        societa = input("Società sportiva: ").strip().title()
        partecipante = [nome, cognome, eta, societa]
        partecipanti.append(partecipante)
    elif scelta == "S":
        if len(partecipanti) > 0:
            print("\033[32m\n=== STAMPA PARTECIPANTI ===\033[0m")
            for partecipante in partecipanti:
                print(partecipante)
        else:
            print("\033[33m\nNessun partecipante.\033[0m")
    elif scelta == "U":
        print("\n=== USCITA MENU' ===")
        finito = True
    else:
        print("\033[31m\nScelta NON valida.\033[0m")