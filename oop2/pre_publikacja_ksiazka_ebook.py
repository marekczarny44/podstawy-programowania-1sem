class Publikacja:
    def __init__(self, tytul, autor, rok_wydania):
        self.tytul = tytul
        self.autor = autor
        self.rok_wydania = rok_wydania
    def opis(self):
        return f"Publikacja pt. {self.tytul} autorstwa {self.autor} ({self.rok_wydania})"


class Ksiazka(Publikacja):
    def opis(self):
        opis_ksiazki = super().opis()
        return f"{opis_ksiazki.replace('Publikacja', 'Książka')}"
        #return f"Książka pt. {self.tytul} autorstwa {self.autor} ({self.rok_wydania})"

class Ebook(Ksiazka):
    def __init__(self, tytul, autor, rok_wydania, typ_pliku):
        super().__init__(tytul, autor, rok_wydania)
        self.typ_pliku = typ_pliku

    def opis(self):
        opis_ksiazki = super().opis()
        return f"{opis_ksiazki.replace('Książka', 'Ebook')}"

def wyswietl_opis(obiekt):
    print(obiekt.opis())

publikacja1 = Publikacja("artykuł", "ja", "2026")
ksiazka1 = Ksiazka("ksiazka", "ktos", "2025")
ebook1 = Ebook("ebook", "szef", "2020", "pdf")

wyswietl_opis(publikacja1)
wyswietl_opis(ksiazka1)
wyswietl_opis(ebook1)
