# ESERCIZIO 33

import random

def genera_id(nome: str, cognome: str, data_nascita: str) -> str:
    numero_casuale = random.randint(100, 999)
    return nome[:2] + cognome[-2:] + data_nascita[-2:] + "-" +  str(numero_casuale)

nome = input("Nome: ").strip().upper()
cognome = input("Cognome: ").strip().upper()
data_nascita = input("Data di nascita (DD/MM/YYYY): ").strip()

id = genera_id(nome, cognome, data_nascita)
print(f"ID generato: {id}")