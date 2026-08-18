class Rectangle:
    """
    Represents a rectangle with a given width and height.

    Example:
    r = Rectangle(4, 5)
    r.area()       -> 20
    r.perimeter()  -> 18
    """

    def __init__(self, width, height):
        self.width = width
        self.height = height


    def area(self):
        area = self.width * self.height
        return area

    def perimeter(self):
        perimeter = 2 * (self.width + self.height)
        return perimeter
