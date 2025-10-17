from abc import ABCMeta, abstractmethod

# Abstract Base Class
class Shape(metaclass=ABCMeta):
    @abstractmethod
    def area(self):
        pass  # abstract methods should not have implementation

# Concrete subclass: Square
class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        print("Area of square =", self.side * self.side)

# Concrete subclass: Rectangle
class Rectangle(Shape):
    def __init__(self, width, length):
        self.width = width
        self.length = length

    def area(self):
        print("Area of rectangle =", self.width * self.length)

# Creating objects
square_obj = Square(4)
rect_obj = Rectangle(5, 10)

# Calling area methods
square_obj.area()
rect_obj.area()
