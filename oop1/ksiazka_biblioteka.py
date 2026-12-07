class Ksiazka:
    def __init__(self, tytul, autor, rok_wydania):
        self.tytul = tytul
        self.autor = autor
        self.rok_wydania = rok_wydania

    def __str__(self):
        return f"{self.tytul} - {self.autor} ({self.rok_wydania})"

class Biblioteka:
    def __init__(self):
        self.ksiazki = []

    def dodaj(self, k):
        self.ksiazki.append(k)
        print("Pomyślnie dodano do biblioteki")

    def szukaj(self, tytul):
        szukany = tytul.strip().lower()
        for ksiazka in self.ksiazki:
            if ksiazka.tytul.strip().lower() == szukany:
                return ksiazka
        return None

    def lista(self):
        print([str(ksiazka) for ksiazka in self.ksiazki])

b = Biblioteka()

for i in range(3):
    t = input("Podaj tytuł: ")
    a = input("Podaj autora: ")
    r = input("Podaj rok wydania: ")
    nowa_ksiazka = Ksiazka(t, a, r)
    b.dodaj(nowa_ksiazka)


