import math

class Wektor2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return f"Suma: {Wektor2D(self.x + other.x, self.y + other.y)}"

    def dlugosc(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def __str__(self):
        return f"Wektor({self.x}, {self.y}), dlugosc: {self.dlugosc():.2f}"

x1 = int(input("x: "))
y1 = int(input("y: "))
x2 = int(input("x: "))
y2 = int(input("y: "))

wektor1 = Wektor2D(x1, y1)
wektor2 = Wektor2D(x2, y2)
print(wektor1)
print(wektor2)
print(wektor1 + wektor2)
