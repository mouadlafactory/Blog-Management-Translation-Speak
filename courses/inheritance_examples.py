"""
Object-Oriented Programming (OOP) - Inheritance Example
This file demonstrates the concept of inheritance in Python with practical examples.
"""

# Base Class (Parent Class)
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self):
        print("Some generic animal sound")
    
    def introduce(self):
        print(f"I am {self.name}, a {self.species}")

# Derived Class (Child Class) - Single Inheritance
class Dog(Animal):
    def __init__(self, name, breed, age):
        # Call the parent class's __init__ method
        super().__init__(name, species="Dog")
        self.breed = breed
        self.age = age
    
    # Override the parent class method
    def make_sound(self):
        print("Woof! Woof!")
    
    # Add a new method specific to Dog class
    def fetch(self):
        print(f"{self.name} is fetching the ball!")

# Another Derived Class
class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name, species="Cat")
        self.color = color
    
    def make_sound(self):
        print("Meow!")
    
    def scratch(self):
        print(f"{self.name} is scratching!")

# Example of Multiple Inheritance
class Pet:
    def __init__(self, owner):
        self.owner = owner
    
    def show_owner(self):
        print(f"My owner is {self.owner}")

class HouseCat(Cat, Pet):
    def __init__(self, name, color, owner):
        Cat.__init__(self, name, color)
        Pet.__init__(self, owner)

# Usage Examples
if __name__ == "__main__":
    print("\n=== Basic Inheritance Example ===")
    dog = Dog("Buddy", "Golden Retriever", 3)
    dog.introduce()  # Method from parent class
    dog.make_sound() # Overridden method
    dog.fetch()      # Method specific to Dog class

    print("\n=== Another Inheritance Example ===")
    cat = Cat("Whiskers", "Orange")
    cat.introduce()
    cat.make_sound()
    cat.scratch()

    print("\n=== Multiple Inheritance Example ===")
    house_cat = HouseCat("Luna", "White", "Alice")
    house_cat.introduce()    # From Animal class
    house_cat.make_sound()   # From Cat class
    house_cat.show_owner()   # From Pet class

"""
Key Concepts Demonstrated:
1. Basic Inheritance: Dog and Cat inherit from Animal
2. Method Overriding: make_sound() is overridden in derived classes
3. super() function: Used to call parent class methods
4. Multiple Inheritance: HouseCat inherits from both Cat and Pet
5. Adding New Methods: Each derived class can have its own specific methods
6. Constructor Inheritance: How to properly initialize parent classes

Benefits of Inheritance:
- Code Reusability: Inherit common attributes and methods from parent class
- Method Overriding: Customize behavior in child classes
- Hierarchical Structure: Create logical hierarchies of classes
- Extensibility: Easy to add new features to derived classes
""" 