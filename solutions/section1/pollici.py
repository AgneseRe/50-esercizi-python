# ESERCIZIO 6

import math

CM_PER_POLLICE = 2.54

larghezza = float(input("Larghezza (in cm): "))
lunghezza = float(input("Lunghezza (in cm): "))

diagonale = math.sqrt(larghezza**2 + lunghezza**2)
pollici = int(diagonale / CM_PER_POLLICE)

print(f"TV da {pollici} pollici")