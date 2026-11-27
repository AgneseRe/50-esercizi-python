# ESERCIZIO 29

def perimetro_area(base: float, altezza: float) -> tuple:
    perimetro = 2 * (base + altezza)
    area = base * altezza
    return perimetro, area # parentesi tonde omesse

base = float(input("Base: ").strip())
altezza = float(input("Altezza: ").strip())

p, a = perimetro_area(base, altezza) # unpacking

print(f"Perimetro: {p} cm")
print(f"Area: {a} cm\u00b2")