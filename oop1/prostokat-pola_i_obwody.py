class Prostokat:
    def __init__(self, szerokosc, wysokosc):
        self.szerokosc = szerokosc
        self.wysokosc = wysokosc

    def __str__(self):
        return f"Prostokąt({self.szerokosc}x{self.wysokosc})"

    def pole(self):
        return self.szerokosc * self.wysokosc
        

    def obwod(self):
        return 2*self.szerokosc + 2*self.wysokosc

szer = int(input("Podaj szerokosc: "))
wys = int(input("Podaj wysokosc: "))
b = Prostokat(szer, wys)
print(b)
print(f"Pole: {b.pole()}")
print(f"Obwód: {b.obwod()}")
