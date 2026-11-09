# ESERCIZIO 19

menu = ["spaghetti", "trofie", "milanese", "caesar salad"]
tempi = [15, 12, 25, 10]

piatto_esistente = False    # all'inizio piatto NON esistente

while not piatto_esistente:
    piatto = input("Quale piatto desideresti? ").strip().lower()
    if piatto in menu:
        # l'utente ha indicato un piatto esistente
        print("Piatto disponibile.")

        # cerco la posizione in cui si trova il piatto indicato
        # dall'utente nella lista 'menu'. Nella stessa posizione
        # in lista 'tempi' troverò il tempo di preparazione.
        pos = menu.index(piatto)
        print(f"Arriverà in {tempi[pos]} minuti.")
        
        # setto 'piatto_esistente' a True (fa uscire dal ciclo)
        piatto_esistente = True
    else:
        # l'utente ha indicato un piatto NON esistente
        print("Piatto NON disponibile. Leggi il menù e riprova")