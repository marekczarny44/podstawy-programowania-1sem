from abc import ABC, abstractmethod

class RegulaDetekcji(ABC):
    """Abstrakcyjna klasa bazowa dla regul detekcji IDS"""
    @abstractmethod
    def analizuj(self, pakiet):
        # Analizuje pakiet i zwraca True jeśli wykryto zagrożenie
        pass

    @abstractmethod
    def pobierz_nazwe(self):
        # Zwraca nazwe reguły detekcji
        pass

    def loguj_wykrycie(self, pakiet):
        """Loguje informacje o wykryciu zagrozenia"""
        print(f"[ALERT] Reguła '{self.pobierz_nazwe()}' wykryła zagrożenie!")
        print(f"        Podejrzany pakiet: {pakiet[:50]}...")

class RegulaSQLInjection(RegulaDetekcji):
    """Reguła wykrywające ataki SQL Injecton"""
    def __init__(self):
        self.wzorce = ["SELECT", "DROP", "UNION", "INSERT", "--", "' OR"]

    def analizuj(self, pakiet):
        for wzorzec in self.wzorce:
            if wzorzec in pakiet.upper():
                return True
        return False

    def pobierz_nazwe(self):
        return "SQL Injection Detection"

class RegulaXSS(RegulaDetekcji):
    """Reguła wykrywająca ataki XSS"""
    def __init__(self):
        self.wzorce = ['<script>', 'javascript:', 'onerror=', 'onload=']

    def analizuj(self, pakiet):
        for wzorzec in self.wzorce:
            if wzorzec in pakiet.lower():
                return True
        return False

    def pobierz_nazwe(self):
        return "XSS Detection"


reguly = [RegulaSQLInjection(), RegulaXSS()]

pakiety_testowe = [
    "GET /search?q=laptop HTTP/1.1",
    "GET /user?id=1' OR '1'='1 HTTP/1.1",
    "POST /comment body=<script>alert('xss')</script>",
    "GET /page?callback=javascript:alert(1) HTTP/1.1"
]

for pakiet in pakiety_testowe:
    print(f"\nAnaliza: {pakiet}")
    for regula in reguly:
        if regula.analizuj(pakiet):
            regula.loguj_wykrycie(pakiet)
