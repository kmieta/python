

from points import Point

class Rectangle:
    """Klasa reprezentująca prostokąty na płaszczyźnie."""

    def __init__(self, x1, y1, x2, y2):
        # Chcemy, aby x1 < x2, y1 < y2.
        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)
        if x1 >= x2 or y1 >= y2:
            raise ValueError("x1 < x2, y1 < y2")

    def __str__(self):          # "[(x1, y1), (x2, y2)]"
        return f'[{self.pt1.x, self.pt1.y}, {self.pt2.x, self.pt2.y}]'

    def __repr__(self):         # "Rectangle(x1, y1, x2, y2)"
        return f'Rectangle{self.pt1.x, self.pt1.y, self.pt2.x, self.pt2.y}'

    def __eq__(self, other):    # obsługa rect1 == rect2
        if not isinstance(other, Rectangle):
            raise ValueError("Musi być prostokątem")
        return self.pt1 == other.pt1 and self.pt2 == other.pt2

    def __ne__(self, other):
        if not isinstance(other, Rectangle):
            raise ValueError("Musi być prostokątem")       # obsługa rect1 != rect2
        return not self == other

    def center(self):           # zwraca środek prostokąta
        return Point((self.pt1.x + self.pt2.x)/2 , (self.pt1.y + self.pt2.y)/2)

    def area(self):             # pole powierzchni
        a = abs(self.pt2.y - self.pt1.y)
        b = abs(self.pt2.x - self.pt1.x)
        return a * b

    def move(self, x, y):       # przesunięcie o (x, y)
        self.pt1.x += x
        self.pt1.y += y
        self.pt2.x += x
        self.pt2.y += y

    def intersection(self, other):  # część wspólna prostokątów
        if not isinstance(other, Rectangle):
            raise ValueError("Musi być prostokątem")
        if self.pt2.x < other.pt1.x or self.pt2.y < other.pt1.y or other.pt2.x < self.pt1.x or other.pt2.y < self.pt1.y:
            return None
        return Rectangle(max(self.pt1.x,other.pt1.x),max(self.pt1.y,other.pt1.y),min(self.pt2.x,other.pt2.x),min(self.pt2.y,other.pt2.y))
        

    def cover(self, other):     # prostąkąt nakrywający oba
        if not isinstance(other, Rectangle):
            raise ValueError("Musi być prostokątem")
        return Rectangle(min(self.pt1.x,other.pt1.x),min(self.pt1.y,other.pt1.y),max(self.pt2.x,other.pt2.x),max(self.pt2.y,other.pt2.y))

    def make4(self):            # zwraca krotkę czterech mniejszych
        rectD = Rectangle(self.pt1.x , self.pt1.y,(self.pt2.x - self.pt1.x)/2, (self.pt2.y - self.pt1.y)/2)
        rectC = Rectangle((self.pt2.x - self.pt1.x)/2, self.pt1.y,self.pt2.x, (self.pt2.y - self.pt1.y)/2)
        rectA = Rectangle(self.pt1.x , (self.pt2.y - self.pt1.y)/2, (self.pt2.x - self.pt1.x)/2, self.pt2.y)
        rectB = Rectangle((self.pt2.x - self.pt1.x)/2,(self.pt2.y - self.pt1.y)/2, self.pt2.x, self.pt1.y)
        return rectA , rectB , rectC , rectD
        # A-------B   po podziale  A---+---B
        # |       |                |   |   |
        # |       |                +---+---+
        # |       |                |   |   |
        # D-------C                D---+---C

# Kod testujący moduł.

import unittest

class TestRectangle(unittest.TestCase): pass