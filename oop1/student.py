class Student:
    def __init__(self, imie, numer_indeksu, oceny):
        self.imie = imie
        self.numer_indeksu = numer_indeksu
        self.oceny = []

    def dodaj_ocene(self, ocena):
        self.oceny.append(ocena)

    def srednia(self):
        if len(self.oceny) == 0:
            print("Brak ocen")
        else:
            return sum(self.oceny)/len(self.oceny)

    def __str__(self):
        return f"Student {self.imie} ({self.numer_indeksu}), srednia: {self.srednia():.2f}"

imie = input("Imie: ")
numer_indeksu = int(input("Numer indeksu: "))
n = int(input("Podaj ilość ocen do wprowadzenia: "))
oceny = []

s1 = Student(imie, numer_indeksu, oceny)

for i in range(n):
    o = float(input("Podaj oceny: "))
    s1.dodaj_ocene(o)

print(s1)
