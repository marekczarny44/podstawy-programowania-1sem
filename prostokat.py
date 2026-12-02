class Prostokat:
    def __init__(self, szerokosc, wysokosc):
        self.szerokosc = szerokosc
        self.wysokosc = wysokosc

    def pole(self):
        return f"Pole: {self.szerokosc * self.wysokosc}"

    def obwod(self):
        return f"Obwód: {self.szerokosc * 2 + self.wysokosc * 2}"

    def __str__(self):
        return f"Prostokat {self.szerokosc}x{self.wysokosc}"

s = int(input("Podaj szerokosc: "))
w = int(input("Podaj wysokosc: "))
prostokat1 = Prostokat(s, w)
print(prostokat1)
print(prostokat1.pole())
print(prostokat1.obwod())
