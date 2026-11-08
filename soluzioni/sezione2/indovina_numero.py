# ESERCIZIO 16

NUMERO_DA_INDOVINARE = 2
NUMERO_TENTATIVI_MAX = 3

print("=== INDOVINA IL NUMERO ===")
print("Gioca inserendo un numero compreso tra 1 e 10")

tentativi_fatti = 0
indovinato = False
while tentativi_fatti < NUMERO_TENTATIVI_MAX and not indovinato:
    numero = int(input(f"Tentativo {tentativi_fatti+1}: "))
    tentativi_fatti += 1
    if numero == NUMERO_DA_INDOVINARE:
        print("\033[32mHai vinto!\033[0m")
        indovinato = True
    else:
        if tentativi_fatti == NUMERO_TENTATIVI_MAX:
            print("\033[31mHai perso.\033[0m")
        else:
            print("\033[33mRitenta.\033[0m")