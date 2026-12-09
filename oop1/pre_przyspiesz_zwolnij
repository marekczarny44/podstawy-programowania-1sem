class Samochod:
    def __init__(self):
        self.__predkosc = 0

    @property
    def predkosc(self) -> int:
        return self.__predkosc

    def przyspiesz(self, wartosc: int) -> None:
        if wartosc > 0:
            self.__predkosc += wartosc
        else:
            print("Ujemna wartość prędkości")

    def zwolnij(self, wartosc: int) -> None:
        if wartosc > 0:
            self.__predkosc = max(0, self.__predkosc - wartosc)
        else:
            print("Ujemna wartość prędkości")

obiekt1 = Samochod()
print(obiekt1.predkosc)
obiekt1.przyspiesz(100)
print(obiekt1.predkosc)
obiekt1.przyspiesz(-20)
print(obiekt1.predkosc)
obiekt1.zwolnij(20)
print(obiekt1.predkosc)
obiekt1.zwolnij(30)
print(obiekt1.predkosc)
obiekt1.zwolnij(-20)
print(obiekt1.predkosc)
