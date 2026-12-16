from abc import ABC, abstractmethod
import math

class Figura(ABC):

    @abstractmethod
    def pole(self):
        pass

    @abstractmethod
    def obwod(self):
        pass

class Kolo(Figura):
    def __init__(self, promien):
        self.promien = promien

    def pole(self):
        return math.pi * self.promien ** 2

    def obwod(self):
        return 2 * math.pi * self.promien

class Prostokat(Figura):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def pole(self):
        return self.a*self.b

    def obwod(self):
        return 2 * (self.a + self.b)
