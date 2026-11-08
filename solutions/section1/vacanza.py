# ESERCIZIO 7

COSTO_FISSO_AGENZIA1 = 130
COSTO_FISSO_AGENZIA2 = 110
COSTO_GIORNO_AGENZIA1 = 80
COSTO_GIORNO_AGENZIA2 = 85

giorni = int(input("Quanti giorni intende pernottare? "))

costo1 = COSTO_FISSO_AGENZIA1 + giorni * COSTO_GIORNO_AGENZIA1
costo2 = COSTO_FISSO_AGENZIA2 + giorni * COSTO_GIORNO_AGENZIA2

print(f"Proposta agenzia1: € {costo1:.2f}")
print(f"Proposta agenzia2: € {costo2:.2f}")