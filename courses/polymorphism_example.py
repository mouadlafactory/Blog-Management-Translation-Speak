"""
Simple example demonstrating Polymorphism in Python

Polymorphism allows objects of different classes to be treated as objects of a common base class.
Two main types of Polymorphism:
1. Method Overriding: Same method name in different classes (inheritance-based)
2. Method Overloading: Same method handling different types/number of parameters
"""

# Base class
class Shape:
    def __init__(self, name):
        self.name = name
    
    def area(self):
        # Base method that will be overridden
        pass
    
    def describe(self):
        # Base method that will be overridden
        return f"I am a {self.name}"


# Derived class 1
class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius
    
    # Override area method
    def area(self):
        return 3.14 * self.radius * self.radius
    
    # Override describe method
    def describe(self):
        return f"{super().describe()} with radius {self.radius}"


# Derived class 2
class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height
    
    # Override area method
    def area(self):
        return self.width * self.height
    
    # Override describe method
    def describe(self):
        return f"{super().describe()} with width {self.width} and height {self.height}"


# Derived class 3
class Square(Rectangle):
    def __init__(self, side):
        # Square is a special rectangle where width = height
        super().__init__(side, side)
        self.name = "Square"  # Override the name
    
    # No need to override area() - uses Rectangle's area method
    
    # Override describe method
    def describe(self):
        return f"{super().describe()}"


# Example of method overloading through default parameters
class Calculator:
    def add(self, x, y=0, z=0):
        """
        Method overloading through default parameters
        Can handle:
        - add(x)    : adds x to itself
        - add(x, y) : adds two numbers
        - add(x,y,z): adds three numbers
        """
        return x + y + z
    
    def multiply(self, *args):
        """
        Method overloading through variable arguments
        Can handle any number of parameters
        """
        result = 1
        for num in args:
            result *= num
        return result


# Example usage
if __name__ == "__main__":
    # Create different shapes
    circle = Circle(5)
    rectangle = Rectangle(4, 6)
    square = Square(3)
    
    # List of different shapes - Polymorphism in action!
    shapes = [circle, rectangle, square]
    
    print("=== Shape Examples ===")
    # Same method call, different behaviors
    for shape in shapes:
        print(f"{shape.describe()}")
        print(f"Area: {shape.area()}\n")
    
    print("=== Calculator Examples ===")
    # Method overloading examples
    calc = Calculator()
    
    # Different ways to use the same method
    print(f"Add one number: {calc.add(5)}")
    print(f"Add two numbers: {calc.add(5, 3)}")
    print(f"Add three numbers: {calc.add(5, 3, 2)}")
    
    # Variable number of arguments
    print(f"Multiply two numbers: {calc.multiply(5, 3)}")
    print(f"Multiply four numbers: {calc.multiply(2, 3, 4, 5)}")

"""
Key Concepts Demonstrated:

1. Method Overriding (Runtime Polymorphism):
   - Same method name in different classes
   - Each class implements its own version
   - Called based on the actual object type

2. Method Overloading (Compile-time Polymorphism):
   - Same method handling different parameters
   - In Python, achieved through:
     a) Default parameters
     b) Variable arguments (*args)
     c) Type checking

3. Benefits of Polymorphism:
   - Code reusability
   - Flexibility
   - Clean and maintainable code
   - Reduces complexity
""" 