class KontoBankowe:
    def __init__(self, wlasciciel, saldo=0):
        self.saldo = saldo
        self.wlasciciel = wlasciciel

    def __str__(self):
        return f"Konto({self.wlasciciel}): {self.saldo}"

    def wplata(self, kwota):
        self.saldo += kwota
        print(f"Wpłacono: {kwota}. Saldo: {self.saldo}")

    def wyplata(self, kwota):
        if kwota > self.saldo:
            print("Brak środków!")
        else:
            self.saldo -= kwota
            print(f"Wypłacono {kwota}. Saldo: {self.saldo}")

imie = input("Podaj imię: ")
kw_wplaty = int(input("Podaj kwotę wpłaty: "))
kw_wyplaty = int(input("Podaj kwotę wypłaty: "))

user = KontoBankowe(imie)
user.wplata(kw_wplaty)
user.wyplata(kw_wyplaty)
print(user)
