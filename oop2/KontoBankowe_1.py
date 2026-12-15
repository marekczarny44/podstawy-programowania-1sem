class KontoBankowe:
    def __init__(self, wlasciciel):
        self.__wlasciciel = wlasciciel
        self.__saldo = 0

    def wplata(self, kwota):
        if kwota > 0:
            self.__saldo += kwota
            print(f"Wplata: {kwota:.2f} zl")
        else:
            print("Blad: kwota musi być dodatnia")

    def wyplata(self, kwota):
        if kwota > 0:
            if kwota <= self.__saldo:
                self.__saldo -= kwota
                print(f"Wyplata: {kwota:.2f} zl")
            else:
                print("Blad: za mało srodkow")
        else:
            print("Blad: kwota musi być dodatnia")

    @property
    def saldo(self):
        return self.__saldo

    def __str__(self):
        return f"Konto {self.__wlasciciel}: {self.__saldo:.2f} zl"

imie = input("Podaj imie: ")
konto1 = KontoBankowe(imie)

while True:
    cmd = input(">>> ")
    if cmd.startswith("wplata"):
        kwota = float(cmd.split()[1])
        konto1.wplata(kwota)
    elif cmd.startswith("wyplata"):
        kwota = float(cmd.split()[1])
        konto1.wyplata(kwota)
    elif cmd.startswith("saldo"):
        print(f"Saldo: {konto1.saldo:.2f} zl")
    elif cmd.startswith("koniec"):
        break
