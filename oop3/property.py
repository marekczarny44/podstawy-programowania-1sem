class PoziomZagrozenia:
    """Klasa reprezentująca poziom zagrożenia z kontrolą wartości"""

    def __init__(self, wartosc):
        self._wartosc = 0
        self.wartosc = wartosc

    @property
    def wartosc(self):
        """Getter - zwraca wartość poziomu zagrożenia."""
        return self._wartosc

    @wartosc.setter
    def wartosc(self, nowa_wartosc):
        """Setter - waliduje i ustawia wartość"""
        if not isinstance(nowa_wartosc, int):
            raise TypeError("Wartość musi byc liczbą całkowitą")
        if not (0 <= nowa_wartosc <= 10):
            raise ValueError("Wartość musi być w zakresie 0-10")
        self._wartosc = nowa_wartosc

    @property
    def kategoria(self):
        """Właściwość tylko do odczytu - obliczana dynamicznie"""
        if self._wartosc <= 3:
            return "NISKI"
        elif self._wartosc <= 6:
            return "ŚREDNI"
        else:
            return "WYSOKI"

alert = PoziomZagrozenia(5)
print(f"Wartość: {alert.wartosc}, Kategoria: {alert.kategoria}")

alert.wartosc = 9
print(f"Wartość: {alert.wartosc}, Kategoria: {alert.kategoria}")
