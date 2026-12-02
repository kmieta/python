import pytest
from points import Point
from newrectangles import Rectangle

class TestRectanlge:

    @classmethod
    def setup_class(self):
        self.rectangle12 = Rectangle(1, 2, 3, 4)
        self.rectangle1212 = Rectangle(1, 2, 3, 4)
        self.rectangle24 = Rectangle(2, 2, 4, 4)
        self.rectangle36 = Rectangle(3, 3, 6, 6)
        self.rectangle58 = Rectangle(5, 5, 8, 8)
        self.point22 = Point(2,2)
        self.point44 = Point(4,4)
        self.point33 = Point(3,3)
        self.point66 = Point(6,6)

    def test_init(self):
        pytest.raises(ValueError, lambda: Rectangle(4, 8 ,2, 4))
        pytest.raises(ValueError, lambda: Rectangle( 4, 4, 8, 4))

    def test_str(self):
        assert str(self.rectangle12) == "[(1, 2), (3, 4)]"
        assert str(self.rectangle24) == "[(2, 2), (4, 4)]"
        assert str(self.rectangle36) == "[(3, 3), (6, 6)]"

    def test_repr(self):
        assert repr(self.rectangle12) == "Rectangle(1, 2, 3, 4)"
        assert repr(self.rectangle24) == "Rectangle(2, 2, 4, 4)"
        assert repr(self.rectangle36) == "Rectangle(3, 3, 6, 6)"

    def test_eq(self):
       assert (self.rectangle12 == self.rectangle1212) == True
       assert (self.rectangle12 == self.rectangle24) == False
       assert (self.rectangle24 == self.rectangle36) == False

    def test_ne(self):
       assert (self.rectangle12 != self.rectangle1212) == False
       assert (self.rectangle24 != self.rectangle36) == True
       assert (self.rectangle24 != self.rectangle12) == True

    def test_center(self):
       assert self.rectangle12.center() == Point(2, 3)
       assert self.rectangle24.center() == Point(3, 3)

    def test_area(self):
       assert self.rectangle24.area() == 4
       assert self.rectangle36.area() == 9
       assert self.rectangle12.area() == 4

    def test_move(self):
        moveRectangle12 = Rectangle(1 ,2 ,3 ,4)
        moveRectangle12.move(1 ,1)
        assert moveRectangle12 == Rectangle(2 ,3 ,4 ,5)
        moveRectangle24 = Rectangle(2 ,2 ,4 ,4)
        moveRectangle24.move(2, 2)
        assert moveRectangle24 == Rectangle(4 ,4 ,6 ,6)

    def test_intersection(self):
        pytest.raises(ValueError, self.rectangle24.intersection, 3)
        assert (self.rectangle24.intersection(self.rectangle36) == Rectangle(3, 3, 4, 4))
        assert (self.rectangle24.intersection(self.rectangle58) is None)

    def test_cover(self):
        pytest.raises(ValueError, self.rectangle24.cover, 3)
        coverTest = self.rectangle24.cover(self.rectangle36)
        assert coverTest == Rectangle(2, 2, 6, 6)

    def test_make4(self):
        rectA, rectB, rectC, rectD = self.rectangle24.make4()
        assert rectA == Rectangle(2, 3, 3, 4)
        assert rectB == Rectangle(3, 3, 4, 4)
        assert rectC == Rectangle(3, 2, 4, 3)
        assert rectD == Rectangle(2, 2, 3, 3)

    def test_from_points(self):
        assert self.rectangle24 == Rectangle.from_points((self.point22, self.point44))
        assert self.rectangle36 == Rectangle.from_points([self.point33, self.point66])

    def test_coordinates(self):
        assert self.rectangle24.pt1.x == self.rectangle24.left
        assert self.rectangle24.pt1.y == self.rectangle24.bottom
        assert self.rectangle24.pt2.x == self.rectangle24.right
        assert self.rectangle24.pt2.y == self.rectangle24.top
        assert self.rectangle24.height == 2
        assert self.rectangle24.width == 2

    def test_corners(self):
        assert self.rectangle24.bottomleft == Point(2,2)
        assert self.rectangle24.bottomright == Point(4,2)
        assert self.rectangle24.topleft == Point(2,4)
        assert self.rectangle24.topright == Point(4,4)

    def test_center(self):
       assert (self.rectangle12.center == Point(2, 3)) == True
       assert (self.rectangle24.center == Point(3, 3)) == True