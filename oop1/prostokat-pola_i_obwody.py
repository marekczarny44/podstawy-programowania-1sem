class Prostokat:
    def __init__(self, szerokosc, wysokosc):
        self.szerokosc = szerokosc
        self.wysokosc = wysokosc

    def __str__(self):
        return f"Prostokąt({self.szerokosc}, {self.wysokosc})"

    def pole(self):
        pole = self.szerokosc * self.wysokosc
        return f"Pole: {pole}"

    def obwod(self):
        obwod = 2*self.szerokosc + 2*self.wysokosc
        return f"Obwód: {obwod}"

szer = int(input("Podaj szerokosc: "))
wys = int(input("Podaj wysokosc: "))
b = Prostokat(szer, wys)
print(b)
print(b.pole())
print(b.obwod())