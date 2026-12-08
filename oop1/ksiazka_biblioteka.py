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

    def szukaj(self, tytul):
        szukany = tytul.strip().lower()
        for ksiazka in self.ksiazki:
            if ksiazka.tytul.strip().lower() == szukany:
                print(ksiazka)
        return None

    def lista(self):
        for k in self.ksiazki:
            print(k)

b = Biblioteka()

for i in range(3):
    t = input("Podaj tytuł: ")
    a = input("Podaj autora: ")
    r = input("Podaj rok wydania: ")
    nowa_ksiazka = Ksiazka(t, a, r)
    b.dodaj(nowa_ksiazka)

b.lista()

check = input("Wprowadź tytuł do sprawdzenia: ")
b.szukaj(check)