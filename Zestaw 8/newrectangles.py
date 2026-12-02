from points import Point
from rectangles import Rectangle as RectangleOld

class Rectangle(RectangleOld):
    @classmethod
    def from_points(cls, points): 
        newRectangle = cls(points[0].x,points[0].y,points[1].x,points[1].y)
        return newRectangle

    @property
    def top(self):
        return self.pt2.y

    @property
    def bottom(self):
        return self.pt1.y

    @property
    def left(self):
        return self.pt1.x

    @property
    def right(self):
        return self.pt2.x

    @property
    def width(self):
        return self.right - self.left

    @property
    def height(self):
        return self.top - self.bottom

    @property
    def topleft(self):
        return Point(self.left, self.top)

    @property
    def bottomleft(self):
        return Point(self.left, self.bottom)

    @property
    def topright(self):
        return Point(self.right, self.top)

    @property
    def bottomright(self):
        return Point(self.right, self.bottom)

    @property
    def center(self):
        return Point((self.pt1.x + self.pt2.x)/2 , (self.pt1.y + self.pt2.y)/2)
    