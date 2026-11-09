# ESERCIZIO 18

menu = ["spaghetti", "trofie", "milanese", "caesar salad"]

piatto = input("Quale piatto desideresti? ").strip().lower()

if piatto in menu:
    print("Il tuo piatto arriverà presto!")
else:
    print("Piatto NON disponibile. Leggi il menù...")