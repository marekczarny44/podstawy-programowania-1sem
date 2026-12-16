class Kolo:
    def __init__(self, promien):
        self.promien = promien

    def pole(self):
        return 3.14159 * self.promien**2

    def __str__(self):
        return f"Koło(r={self.promien})"

class Kwadrat:
    def __init__(self, bok):
        self.bok = bok

    def pole(self):
        return self.bok**2

    def __str__(self):
        return f"Kwadrat(a={self.bok})"

class Trojkat:
    def __init__(self, podstawa, wysokosc):
        self.podstawa = podstawa
        self.wysokosc = wysokosc

    def pole(self):
        return 0.5 * self.podstawa * self.wysokosc

    def __str__(self):
        return f"Trojkat(a={self.podstawa}, h={self.wysokosc})"

r = float(input("Podaj promien: "))
a = float(input("Podaj bok kwadratu: "))
p = float(input("Podaj dlugosc podstawy: "))
h = float(input("Podaj wysokosc: "))

kolo = Kolo(r)
kwadrat = Kwadrat(a)
trojkat = Trojkat(p, h)

ksztalty = [kolo, kwadrat, trojkat]

for ksztalt in ksztalty:
    print(f"{ksztalt}: pole = {ksztalt.pole():.2f}")