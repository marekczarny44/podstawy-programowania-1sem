class WalidatorHasel:
    """Klasa do walidacji haseł z metodami statycznymi i klasowymi"""

    minimalna_dlugosc = 8

    def __init__(self, haslo):
        self.haslo = haslo

    @staticmethod
    def zawiera_cyfre(tekst):
        """Metoda statyczna - nie potrzebuje dostępu do klasy ani instancji"""
        return any(znak.isdigit() for znak in tekst)

    @classmethod
    def sprawdz_dlugosc(cls, haslo):
        """Metoda klasowa - ma dostęp do atrybutów klasowych przez cls"""
        return len(haslo) >= cls.minimalna_dlugosc

    @classmethod
    def utworz_z_pliku(cls, sciezka):
        """Alternatywny konstruktor - wczytuje haslo z pliku"""
        with open(sciezka, "r") as plik:
            haslo = plik.read().strip()
        return cls(haslo)

# Testowanie
print(WalidatorHasel.zawiera_cyfre("haslo123")) # True
print(WalidatorHasel.sprawdz_dlugosc("abc")) # False
