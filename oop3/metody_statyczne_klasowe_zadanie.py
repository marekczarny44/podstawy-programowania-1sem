"""Tego typu zadań raczej nie będzie na kolokwium"""

import re


class Uzytkownik:
    """Klasa reprezentująca użytkownika systemu bezpieczeństwa"""

    licznik_uzytkownikow = 0
    dozwolone_role = ['admin', 'analyst', 'viewer']

    def __init__(self, login, rola):
        if rola not in self.dozwolone_role:
            raise ValueError(f"Niedozwolona rola: {rola}")
        if not self.waliduj_login(login):
            raise ValueError(f"Nieprawidłowy login: {login}")

        self.login = login
        self.rola = rola
        Uzytkownik.licznik_uzytkownikow += 1


    @staticmethod
    def waliduj_login(login):
        """Waliduje format loginu"""
        if not (3 <= len(login) <= 20):
            return False
        wzorzec = r'^[a-zA-Z0-9_-]+$'
        return bool(re.match(wzorzec, login))

    @classmethod
    def pobierz_statystyki(cls):
        """Zwraca statystyki systemu użytkowników"""
        return {
            'liczba_uzytkownikow': cls.licznik_uzytkownikow,
            'dozwolone_role': cls.dozwolone_role.copy()
        }

    @classmethod
    def utworz_admina(cls, login):
        """Alternatywny konstruktor dla administratora"""
        return cls(login, 'admin')

    def __str__(self):
        return f"Uzytkownik({self.login}, rola={self.rola})"

# Testowanie
print("Test walidacji loginu:")
print(f"'admin_1' - {Uzytkownik.waliduj_login('admin_1')}")
print(f"'ab' - {Uzytkownik.waliduj_login('ab')}")
print(f"'user@name' - {Uzytkownik.waliduj_login('user@name')}")

print("\nTworzenie użytkowników:")
u1 = Uzytkownik("jan_kowalski", "analyst")
u2 = Uzytkownik.utworz_admina("superadmin")
u3 = Uzytkownik("viewer_1", "viewer")

print(u1)
print(u2)
print(u3)

print("\nStatystyki:")
print(Uzytkownik.pobierz_statystyki())
