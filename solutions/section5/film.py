# ESERCIZIO 39

class Film:
    def __init__(self, titolo: str, regista: str, anno: int):
        self.titolo = titolo
        self.regista = regista
        self.anno = anno

    def __str__(self):
        return f"'{self.titolo}' di {self.regista} ({self.anno})"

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

        if len(film_trovati) > 0:
            for film in film_trovati:
                print(film)
        else:
            print(f"\033[33mNon è stato trovato alcun film con regista {regista}.\033[0m")
    
    def stampa_film(self):
        if len(self.lista_film) > 0:
            for film in self.lista_film:
                print(film)
        else:
            print(f"\033[33mNessun film ancora presente.\033[0m")


# Creazione oggetti di classe Videoteca e Film
videoteca = Videoteca()
film1 = Film("Primo film", "Mario Rossi", 2023)
film2 = Film("Secondo film", "Guido Verdi", 2025)
film3 = Film("Terzo film", "Anna Gialli", 2026)
film4 = Film("Quarto film", "Mario Rossi", 2024)

print("=== STAMPA FILM PRIMA DELL'AGGIUNTA ===")
videoteca.stampa_film()

print("\n=== STAMPA FILM DOPO L'AGGIUNTA ===")
videoteca.aggiungi_film(film1)
videoteca.aggiungi_film(film2)
videoteca.aggiungi_film(film3)
videoteca.aggiungi_film(film4)
videoteca.stampa_film()

print("\n=== RICERCA FILM PER REGISTA ===")
videoteca.cerca_film("Mario Rossi")