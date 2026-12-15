from dataclasses import dataclass


@dataclass
class Point2D:
    x: int
    y: int

    def __add__(self, other):
        return Point2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point2D(self.x - other.x, self.y - other.y)

    def __truediv__(self, other):
        return Point2D(self.x / other, self.y / other)

    def __xor__(self, other):
        difference = other - self
        return self + difference / 2

    def __hash__(self):
        return hash((self.x, self.y))
