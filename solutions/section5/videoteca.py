# ESERCIZIO 39

class Film:
    def __init__(self, titolo: str, regista: str, anno: int):
        self.titolo = titolo
        self.regista = regista
        self.anno = anno

    def __str__(self):
        return f"{self.titolo:20s}{self.regista:20s}{self.anno:5d}"

class Videoteca:
    def __init__(self):
        self.lista_film = []

    def aggiungi_film(self, film: Film):
        self.lista_film.append(film)

    def cerca_film(self, regista: str):
        film_trovati = []
        for film in self.lista_film:
            if film.regista == regista:
                film_trovati.append(film)
        return film_trovati
    
    def stampa_film(self):
        if self.lista_film:
            for film in self.lista_film:
                print(film)
        else:
            print(f"\033[33mNessun film ancora presente.\033[0m")


# Creazione della videoteca
videoteca = Videoteca()

# Creazione dei film
film1 = Film("PyCat", "Mario Rossi", 2023)
film2 = Film("Bug life", "Guido Verdi", 2025)
film3 = Film("CTRL + Miao", "Anna Gialli", 2026)
film4 = Film("PythonLand", "Mario Rossi", 2024)

# Stampa iniziale
print("=== STAMPA FILM PRIMA DELL'AGGIUNTA ===")
videoteca.stampa_film()

# Aggiunta dei film
videoteca.aggiungi_film(film1)
videoteca.aggiungi_film(film2)
videoteca.aggiungi_film(film3)
videoteca.aggiungi_film(film4)

# Stampa finale
print("\n=== STAMPA FILM DOPO L'AGGIUNTA ===")
videoteca.stampa_film()

# Ricerca per regista
print("\n=== RICERCA FILM PER REGISTA ===")

regista = "Mario Rossi"
film_trovati = videoteca.cerca_film(regista)

if film_trovati:
    for film in film_trovati:
        print(film)
else:
    print(f"\033[33mNessun film trovato per il regista {regista}.\033[0m")