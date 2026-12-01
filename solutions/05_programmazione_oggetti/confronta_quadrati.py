# ESERCIZIO 44 - dunder methods

class Quadrato:
    def __init__(self, lato: float):
        if lato <= 0:
            raise ValueError("Il lato deve essere maggiore di zero.")
        self.lato = float(lato)

    @property
    def area(self) -> float:
        return self.lato ** 2

    def __str__(self) -> str:
        return f"Quadrato(lato={self.lato}, area={self.area})"

    def __eq__(self, altro: object) -> bool:
        return self.area == altro.area

    def __lt__(self, altro: object) -> bool:
        return self.area < altro.area

    def __le__(self, altro: object) -> bool:
        return self.area <= altro.area

    def __gt__(self, altro: object) -> bool:
        return self.area > altro.area

    def __ge__(self, altro: object) -> bool:
        return self.area >= altro.area


# Test
q1 = Quadrato(4.0)
q2 = Quadrato(6.5)
q3 = Quadrato(4.0)

print("q1:", q1)
print("q2:", q2)
print("q3:", q3)

print("\n--- Confronti ---")
print("q1 == q3:", q1 == q3)   # __eq__
print("q1 != q2:", q1 != q2)   # ricavato automaticamente da __eq__
print("q1 < q2:", q1 < q2)     # __lt__ (più piccolo / meno grande)
print("q2 > q1:", q2 > q1)     # __gt__ (più grande)
print("q1 <= q3:", q1 <= q3)   # __le__
print("q2 >= q1:", q2 >= q1)   # __ge__

print("\n--- Ordinamento con sorted() ---")
quadrati_ordinati = sorted([q2, q1, q3])
for q in quadrati_ordinati:
    print(q)