class Osoba:
    def __init__(self, imie, nazwisko):
        self.imie = imie
        self.nazwisko = nazwisko

    def __str__(self):
        return f"{self.imie} {self.nazwisko}"

class Pracownik(Osoba):
    def __init__(self, imie, nazwisko, stanowisko):
        super().__init__(imie, nazwisko)
        self.stanowisko = stanowisko

    def info(self):
        return f"{super().__str__()} - {self.stanowisko}"

class Kierownik(Pracownik):
    def __init__(self, imie, nazwisko, stanowisko, dzial):
        super().__init__(imie, nazwisko, stanowisko)
        self.dzial = dzial

    def info(self):
        return f"{super().info()}, kierownik działu: {self.dzial}"

imie = input("Podaj imie: ")
nazwisko = input("Podaj nazwisko: ")
stanowisko = input("Podaj stanowisko: ")
dzial = input("Podaj dzial: ")

kierownik = Kierownik(imie, nazwisko, stanowisko, dzial)
print(kierownik.info())

if isinstance(kierownik, Osoba):
    print("Czy Kierownik jest Osobą? True")
if isinstance(kierownik, Pracownik):
    print("Czy Kierownik jest Pracownikiem? True")