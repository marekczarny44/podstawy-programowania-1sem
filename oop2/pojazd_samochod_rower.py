class Pojazd:
    def __init__(self, marka, predkosc_max):
        self.marka = marka
        self.predkosc_max = predkosc_max

    def info(self):
        return f"Pojazd: {self.marka}, max {self.predkosc_max} km/h"

class Samochod(Pojazd):
    def __init__(self, marka, predkosc_max, liczba_drzwi):
        super().__init__(marka, predkosc_max)
        self.liczba_drzwi = liczba_drzwi

    def info(self):
        return f"{super().info().replace('Pojazd', 'Samochod')}, drzwi: {self.liczba_drzwi}"

class Rower(Pojazd):
    def __init__(self, marka, predkosc_max, typ):
        super().__init__(marka, predkosc_max)
        self.typ = typ

    def info(self):
        rower = f"Rower {self.typ}"
        return f"{super().info().replace('Pojazd', rower)}"

marka_sam = input("Podaj markę samochodu: ")
max_sam = float(input("Podaj maksymalną prędkość samochodu: "))
drzwi_sam = int(input("Podaj liczbę drzwi: "))

marka_row = input("Podaj markę roweru: ")
max_row = float(input("Podaj maksymalną prędkość roweru: "))
typ_row = input("Podaj typ roweru: ")

samochod = Samochod(marka_sam, max_sam, drzwi_sam)
rower = Rower(marka_row, max_row, typ_row)

print(samochod.info())
print(rower.info())