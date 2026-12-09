class Ksiazka:
    def __init__(self, tytul, autor):
        self.tytul = tytul
        self.autor = autor

    def __str__(self):
        return f"{self.tytul} - {self.autor}"

class Biblioteka:
    def __init__(self):
        self.ksiazki = []

    def dodaj(self, ksiazka):
        self.ksiazki.append(ksiazka)

    def szukaj(self, fraza):
        return [k for k in self.ksiazki if fraza.lower() in k.tytul.lower()]

    def wypisz_wszystkie(self):
        for k in self.ksiazki:
            print(k)

biblioteka = Biblioteka()

n = int(input("Podaj ilość książek: "))
for i in range(n):
    tytul = input("Podaj tytul: ")
    autor = input("Podaj autora: ")
    k = Ksiazka(tytul, autor)
    biblioteka.dodaj(k)

biblioteka.wypisz_wszystkie()

fraza = input("Podaj frazę do sprawdzenia: ")
wyniki = biblioteka.szukaj(fraza)

if len(wyniki) > 0:
    print("Wyniki wyszukiwania")
    for k in wyniki:
        print(k)
else:
    print("Brak wyników wyszukiwania")
