# ESERCIZIO 5

import math

AREA_PIASTRELLA = 0.25
COSTO_PIASTRELLA = 2.50

larghezza = float(input("Larghezza (in metri): "))
lunghezza = float(input("Lunghezza (in metri): "))

area_stanza = larghezza * lunghezza
numero_piastrelle = math.ceil(area_stanza / AREA_PIASTRELLA)
spesa_totale = numero_piastrelle * COSTO_PIASTRELLA

print(f"La stanza ha un'area pari a {area_stanza:.2f} m\u00b2")
print(f"Sono necessarie {numero_piastrelle} piastrelle")
print(f"La spesa totale da sostenere è € {spesa_totale:.2f}")