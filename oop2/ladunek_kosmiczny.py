class Ladunek:
    def __init__(self, nazwa, waga):
        self.nazwa = nazwa
        self._waga = waga

    @property
    def waga(self):
        return self._waga

    @waga.setter
    def waga(self, i):
        if i <= 0:
            raise ValueError("Waga nie może być ujemna")
        self._waga = i

    def info(self):
        return f"Ładunek: {self.nazwa}, Waga: {self._waga} kg"

    def __add__(self, other):
        return f"Zestaw: {self.nazwa} + {other.nazwa}, Waga: {self._waga + other._waga} kg"

    def __str__(self):
        return Ladunek.info(self)

class LadunekNiebezpieczny(Ladunek):
    def __init__(self, nazwa, waga, poziom_ryzyka):
        super().__init__(nazwa, waga)
        self.poziom_ryzyka = poziom_ryzyka

    def info(self):
        return f"{super().info()} (! RYZYKO: {self.poziom_ryzyka} !)"

    def __str__(self):
        return LadunekNiebezpieczny.info(self)

class LadunekZywnosc(Ladunek):
    def __init__(self, nazwa, waga, data_waznosci):
        super().__init__(nazwa, waga)
        self.data_waznosci = data_waznosci

    def info(self):
        return f"{super().info()}, wazny do: {self.data_waznosci}"

    def __str__(self):
        return LadunekZywnosc.info(self)


nazwa1 = input("Podaj nazwę 1: ")
waga1 = float(input("Podaj wagę 1: "))
nazwa_nieb = input("Podaj nazwę niebezpiecznego: ")
waga_nieb = float(input("Podaj wage niebezpiecznego: "))
ryzyko = input("Podaj ryzyko: ")
nazwa_zyw = input("Podaj nazwe zywnosci: ")
waga_zyw = float(input("Podaj wage zywnosci: "))
data_waz = input("Podaj date waznosci w formacie YYYY-MM-DD: ")

ladunek1 = Ladunek(nazwa1, waga1)
ladunek_nieb = LadunekNiebezpieczny(nazwa_nieb, waga_nieb, ryzyko)
ladunek_zyw = LadunekZywnosc(nazwa_zyw, waga_zyw, data_waz)

print(ladunek1)
print(ladunek_nieb)
print(ladunek_zyw)

print(ladunek1 + ladunek_nieb)