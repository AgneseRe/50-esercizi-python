# ESERCIZIO 44 - dunder methods

class Quadrato:
    def __init__(self, lato: float = 10.0):
        self.lato = lato

    def __str__(self) -> str:
        return f"Quadrato(lato={self.lato})"

    def __eq__(self, altro: object) -> bool:
        if not isinstance(altro, Quadrato):
            return NotImplemented
        return self.lato == altro.lato

    def __lt__(self, altro: object) -> bool:
        if not isinstance(altro, Quadrato):
            return NotImplemented
        return self.lato < altro.lato

    def __le__(self, altro: object) -> bool:
        if not isinstance(altro, Quadrato):
            return NotImplemented
        return self.lato <= altro.lato

    def __gt__(self, altro: object) -> bool:
        if not isinstance(altro, Quadrato):
            return NotImplemented
        return self.lato > altro.lato

    def __ge__(self, altro: object) -> bool:
        if not isinstance(altro, Quadrato):
            return NotImplemented
        return self.lato >= altro.lato
    
    @property
    def lato(self) -> float:
        return self._lato
    
    @lato.setter
    def lato(self, nuovo_lato: float):
        if isinstance(nuovo_lato, (int, float)):
            if nuovo_lato > 0:
                self._lato = float(nuovo_lato)
            else:
                raise ValueError("Il lato deve essere maggiore di 0")
        else:
            raise TypeError("Il lato deve essere un numero")

q1 = Quadrato()
q1.lato = 5.0

q2 = Quadrato()
q2.lato = 2.3

q3 = Quadrato()

print("\n*** DESCRIZIONE QUADRATI ***")
print(f"q1: {q1}")
print(f"q2: {q2}")
print(f"q3: {q3}")

print("\n*** CONFRONTI QUADRATI ***")
print(f"q1 == q3: {q1 == q3}")
print(f"q1 != q2: {q1 != q2}")   # si ricava da __eq__
print(f"q1 < q2 : {q1 < q2}")    
print(f"q2 > q1 : {q2 > q1}")     
print(f"q1 <= q3: {q1 <= q3}")   
print(f"q1 >= q2: {q1 >= q2}")

print("\n*** ORDINAMENTO QUADRATI ***")
quadrati_ordinati = sorted([q1, q2, q3])
for q in quadrati_ordinati:
    print(q)