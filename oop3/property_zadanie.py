from datetime import datetime, timedelta

class Sesja:
    """Klasa reprezentująca sesję użytkownika"""
    def __init__(self, uzytkownik, czas_wygasniecia=1800):
        self.uzytkownik = uzytkownik
        self._czas_utworzenia = datetime.now()
        self._czas_wygasniecia = 1800
        self.czas_wygasniecia = czas_wygasniecia
        self._aktywna = True

    @property
    def czas_wygasniecia(self):
        """Zwraca czas wygaśnięcia sesji w sekundach"""
        return self._czas_wygasniecia

    @czas_wygasniecia.setter
    def czas_wygasniecia(self, sekundy):
        """Ustawia czas wygaśnięcia z walidacją zakresu."""
        if not isinstance(sekundy, int):
            raise TypeError("Czas wygaśnięcia musi być liczbą całkowitą")
        if not (60 <= sekundy <= 3600):
            raise ValueError("Czas wygaśnięcia musi być w zakresie 60-3600 sekund")
        self._czas_wygasniecia = sekundy

    @property
    def pozostaly_czas(self):
        """Zwraca pozostały czas sesji w sekundach"""
        if not self._aktywna:
            return 0
        teraz = datetime.now()
        czas_konca = self._czas_utworzenia + timedelta(seconds=self._czas_wygasniecia)
        roznica = (czas_konca - teraz).total_seconds()
        return max(0, int(roznica))

    @property
    def aktywna(self):
        """Sprawdza czy sesja jest aktywna i nie wygasła"""
        if not self._aktywna:
            return False
        return self.pozostaly_czas > 0

    def zamknij(self):
        self._aktywna = False
        print(f"Sesja użytkownika {self.uzytkownik} została zamknięta")

    def __str__(self):
        status = "aktywna" if self.aktywna else "nieaktywna"
        return f"Sesja({self.uzytkownik}, {status}, pozostało {self.pozostaly_czas}s)"


# Testowanie

sesja = Sesja("admin", 120)
print(f"Czas wygaśnięcia: {sesja.czas_wygasniecia}s")
print(f"Sesja aktywna: {sesja.aktywna}")

sesja.czas_wygasniecia = 300 # Zmiana przez setter
print(f"Nowy czas wygaśnięcia: {sesja.czas_wygasniecia}s")

sesja.zamknij()
print(f"Sesja aktywna po zamknięciu: {sesja.aktywna}")
