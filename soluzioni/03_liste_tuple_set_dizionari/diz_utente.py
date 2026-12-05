# ESERCIZIO 25

nome = input("Nome: ").strip().title()
cognome = input("Cognome: ").strip().title()
eta = int(input("Età: ").strip())

diz_utente = {
    "nome": nome,
    "cognome": cognome,
    "eta": eta
}

print(f"=== PRIMA DELL'AUMENTO DELL'ETA' ===")
print(diz_utente)

diz_utente["eta"] += 1

print(f"\n=== DOPO L'AUMENTO DELL'ETA' ===")
print(diz_utente)