class Shapes():
    def __init__(self,color,is_filled):
        self.color = color
        self.is_filled = is_filled
    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")
class Circle(Shapes):
    def __init__(self,color,is_filled,radius):
        super().__init__(color,is_filled)
        self.radius = radius
    def describe(self):
        print(f"It is a circle of area {3.14 * self.radius *self.radius}")
        super().describe()
class Square(Shapes):
    def __init__(self,color,is_filled,width):
        super().__init__(color,is_filled)
        self.width = width
    def describe(self):
        print(f"It is a square of area {self.width * self.width}")
        super().describe()
class Rectangle(Shapes):
    def __init__(self,color,is_filled,height):
        super().__init__(color,is_filled)
        self.height = height
    
circle = Circle('Red',True, 10)
square = Square('Green',False,12)
rectangle = Rectangle('Blue',True,20)
circle.describe() 
square.describe()
rectangle.describe()