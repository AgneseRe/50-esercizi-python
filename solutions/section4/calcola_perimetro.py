# ESERCIZIO 28

def calcola_perimetro(base: float, altezza: float) -> float:
    return 2 * (base + altezza)

p1 = calcola_perimetro(5.2, 3.1)
p2 = calcola_perimetro(2.8, 7.5)

print(f"Perimetro1: {p1} cm")
print(f"Perimetro2: {p2} cm")