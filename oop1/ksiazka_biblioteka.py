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
        if tytul in self.ksiazki:
            print(Ksiazka)
        else:
            print(None)

k1 = Ksiazka("Lalka", "Bolesław Prus", "1890")
print(k1)
