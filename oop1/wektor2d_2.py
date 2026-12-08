class Wektor2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return Wektor2D(self.x + other.x, self.y + other.y)
    def __str__(self):
        return f'Wektor({self.x}, {self.y})'
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

x1 = int(input('Podaj współrzędną x1: '))
y1 = int(input('Podaj współrzędną xy1: '))
x2 = int(input('Podaj współrzędną x2: '))
y2 = int(input('Podaj współrzędną y2: '))

wektor1 = Wektor2D(x1, y1)
wektor2 = Wektor2D(x2, y2)

print(wektor1)
print(wektor2)
print(wektor1 + wektor2)