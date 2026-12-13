# Blueprint/design for any object
#  classs(combination of properties and behaviour)  # modules and variables

#CLASS
class Car:
    def __init__(self, make, model):  # Corrected the spelling
        self.make = make
        self.model = model

    def drive(self):
        print(f"The {self.make} {self.model} is driving.")


class Cake:
    ingredients = ["flour", "sugar", "eggs"]

    def bake(self):
        print("Baking the cake...")

#OBJECT
my_cake = Cake()  # object creation
my_cake.bake()
# Create an instance of the Car class
my_car1 = Car("kia", "sonet")
my_car1.drive()
my_car2 = Car("Toyota", "Innova")
my_car2.drive()
my_car3 = Car("Kia", "Seltos")
my_car3.drive()


# INHERITANCE
class Parent:
    def __init__(self, name):  # instance method
        self.name = name

    def greet(self):
        print(f"Hello, I am {self.name}")


class Child(Parent):
    def __init__(self, name, age):  # instance method
        super().__init__(name)  # super class
        self.age = age

    def display_age(self):
        print(f"I am {self.age} years old")


# Create an instance of Child
child = Child("Dilip", 25)

# Use the inherited greet method
child.greet()  # Output: Hello, I am Alice

# Use the child's own display_age method
child.display_age()  # Output: I am 10 years old


# ABSTRACTION
from abc import ABC, abstractmethod
#from math  import pi

class Shape(ABC):  # Shape is inherit from ABC
    @abstractmethod
    def area(self):
        pass

# Define the Circle class, which inherits from Shape
class Circle(Shape):   # Circle is inherit from Shape
    def __init__(self, radius):  # Ensure the __init__ method takes a radius parameter
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


# Define the Rectangle class, which inherits from Shape
class Rectangle(Shape):  # Rectangle is inherit from Shape
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


# Create instances
circle = Circle(5)  # Instance/Method
rectangle = Rectangle(4, 6)

# Use the area method from each instance
print("Circle area:", circle.area())  # Output: Circle area: 78.53975
print("Rectangle area:", rectangle.area())  # Output: Rectangle area: 24



# POLYMORPHISM
class ShapePoly:
    def area(self):
        pass

class CirclePoly(ShapePoly):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


class RectanglePoly(ShapePoly):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


# Demonstrate polymorphism
def print_area(shape):
    print(f"The area of the shape is: {shape.area()}")


# Create instances
circle_poly = CirclePoly(5)
rectangle_poly = RectanglePoly(4, 6)

# Use polymorphism to calculate and print areas
print_area(circle_poly)  # camera  # 78.53975
print_area(rectangle_poly)  # app booking # 24

# ENCAPSULATION

class ShapeEnc:
    def area(self):
        pass

class CircleEnc(ShapeEnc):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


class RectangleEnc(ShapeEnc):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


# Create instances
circle_enc = CircleEnc(5)
rectangle_enc = RectangleEnc(4, 6)

print("Circle area:", circle_enc.area())
print("Rectangle area:", rectangle_enc.area())