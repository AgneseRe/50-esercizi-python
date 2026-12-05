# ESERCIZIO 31

def conta_vocali(stringa: str) -> int:
    num_vocali = 0
    for carattere in stringa:
        if carattere.lower() in "aeiou":
            num_vocali += 1
    return num_vocali

stringa = input("Inserisci una stringa: ").strip()
num_vocali = conta_vocali(stringa)

if num_vocali == 1:
    print(f"La stringa '{stringa}' contiene una vocale.")
else:
    print(f"La stringa '{stringa}' contiene {num_vocali} vocali.")

# con operatore ternario
# print(f"La stringa '{stringa}' contiene {'una' if num_vocali == 1 else num_vocali} vocal{'e' if num_vocali == 1 else 'i'}.")