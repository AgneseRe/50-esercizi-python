# ESERCIZIO 34

def trova_carattere_frequente(testo: str) -> str:
    frequenze = {}
    for carattere in testo:
        if carattere.isalpha():
            frequenze[carattere] = frequenze.get(carattere, 0) + 1
    carattere_max = max(frequenze, key=frequenze.get)
    return carattere_max
    

testo = "Spam e bacon sono i migliori amici di un programmatore affamato."
carattere_max = trova_carattere_frequente(testo)
print(f"Il carattere più frequente è '{carattere_max}'")
