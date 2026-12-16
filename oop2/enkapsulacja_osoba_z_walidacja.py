class Osoba:
    def __init__(self, imie, wiek):
        self.__imie = imie
        self.__wiek = wiek

    @property
    def imie(self):
        return self.__imie

    @property
    def wiek(self):
        return self.__wiek

    @wiek.setter
    def wiek(self, v):
        if 0 <= v <= 150:
            self.__wiek = v
        else:
            print("Nieprawidłowy wiek")

    def __str__(self):
        return f"{self.__imie}, wiek: {self.__wiek}"

imie = input("Podaj imię: ")
wiek = int(input("Podaj wiek: "))

osoba = Osoba(imie, wiek)
print(osoba)

osoba.wiek = -5
print(osoba)