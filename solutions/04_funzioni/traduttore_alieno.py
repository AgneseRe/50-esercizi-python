# ESERCIZIO 32

def traduci(stringa: str) -> str:
    traduzioni = {"a": "@", "e": "&", "i": "|", "o": "0", "u": "="}

    stringa_tradotta = ""

    for carattere in stringa:
        carattere_minuscolo = carattere.lower()
        if carattere_minuscolo in traduzioni:
            stringa_tradotta += traduzioni[carattere_minuscolo]
        else:
            stringa_tradotta += carattere
    
    return stringa_tradotta

stringa = input("Stringa da tradurre: ").strip()
stringa_tradotta = traduci(stringa)
print(f"Stringa tradotta: {stringa_tradotta}")