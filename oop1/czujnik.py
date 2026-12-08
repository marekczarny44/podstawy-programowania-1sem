class Czujnik:
    liczba = 0
    def __init__(self, nazwa, wartosc):
        self.nazwa = nazwa
        self.wartosc = wartosc

        Czujnik.liczba += 1

    def __str__(self):
        return f"Czujnik {self.nazwa}: {self.wartosc}"

    def __repr__(self):
        return f"Czujnik('{self.nazwa}', {self.wartosc})"

n = int(input("Podaj ilość linii: "))

tablica = []

for i in range(n):
    rodzaj, temp = input("Wprowadź tekst: ").split()
    c = Czujnik(rodzaj, temp)
    tablica.append(c)

for c in tablica:
    print(c)

print(tablica) # samo wydrukowanie tablicy wywołuje funkcję __repr__
print(f"Liczba czujników: {Czujnik.liczba}")