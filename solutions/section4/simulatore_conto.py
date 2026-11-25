# ESERCIZIO 35

def deposita_saldo(saldo: float) -> float:
    importo = float(input("Quanto vuoi depositare? € "))
    if importo > 0.0:
        saldo += importo
        print("\033[32mDeposito effettuato!\033[0m")
    else:
        print("\033[31mImporto NON valido.\033[0m")
    return saldo

def preleva(saldo: float) -> float:
    importo = float(input("Quanto vuoi prelevare? € "))
    if importo <= 0.0:
        print("\033[31mImporto NON valido.\033[0m")
    elif importo > saldo:
        print("\033[31mFondi insufficienti.\033[0m")
    else:
        saldo -= importo
        print("\033[32mPrelievo effettuato!\033[0m")
    return saldo

def mostra_saldo(saldo: float) -> None:
    print(f"Saldo attuale: € {saldo:.2f}")

def menu():
    saldo = 10_000

    while True:
        print("=== CONTO PYTHON ===")
        print("1. Deposita")
        print("2. Preleva")
        print("3. Mostra saldo")
        print("4. Esci")

        scelta = input("Quale operazione vuoi eseguire? ").strip()

        # Match statements require Python 3.10 or newer
        # match scelta:
        #     case "1":
        #         saldo = deposita_saldo(saldo)
        #     case "2":
        #         saldo = preleva(saldo)
        #     case "3":
        #         mostra_saldo(saldo)
        #     case "4":
        #         print("Arrivederci e grazie.")
        #         break
        #     case _:
        #         print("\033[31mScelta NON valida.\033[0m")
        # print()

        if scelta == "1":
            saldo = deposita_saldo(saldo)
        elif scelta == "2":
            saldo = preleva(saldo)
        elif scelta == "3":
            mostra_saldo(saldo)
        elif scelta == "4":
            print("Arrivederci e grazie.")
            break
        else:
            print("\033[31mScelta NON valida.\033[0m")
        print()

menu()  # esegue la funzione