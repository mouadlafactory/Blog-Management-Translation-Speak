"""
Object-Oriented Programming (OOP) - Encapsulation Example
This file demonstrates the concept of encapsulation in Python with practical examples.

Encapsulation is one of the fundamental principles of OOP that:
1. Bundles data and methods that operate on that data within a single unit (class)
2. Restricts direct access to some of an object's components
3. Helps hide implementation details from the users of the class
"""

class BankAccount:
    def __init__(self, account_holder, initial_balance):
        # Private attributes (denoted by double underscore)
        self.__account_holder = account_holder
        self.__balance = initial_balance
        self.__account_number = "12345"  # In reality, this would be generated
        
        # Protected attribute (denoted by single underscore)
        self._account_type = "Savings"
    
    # Getter method for balance
    def get_balance(self):
        return self.__balance
    
    # Setter method for balance with validation
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            raise ValueError("Balance cannot be negative")
    
    # Method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ${amount}. New balance: ${self.__balance}")
        else:
            raise ValueError("Deposit amount must be positive")
    
    # Method to withdraw money
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self.__balance}")
        else:
            raise ValueError("Invalid withdrawal amount or insufficient funds")


class Employee:
    def __init__(self, name, salary):
        self.__name = name
        self.__salary = salary
    
    # Using property decorator for getter
    @property
    def salary(self):
        return self.__salary
    
    # Using property decorator for setter
    @salary.setter
    def salary(self, new_salary):
        if new_salary < 0:
            raise ValueError("Salary cannot be negative")
        self.__salary = new_salary
    
    # Read-only property (only getter, no setter)
    @property
    def name(self):
        return self.__name


# Example usage
if __name__ == "__main__":
    print("\n=== Bank Account Example ===")
    # Creating a bank account
    account = BankAccount("John Doe", 1000)
    
    # Accessing data through methods (encapsulation)
    print(f"Initial balance: ${account.get_balance()}")
    
    # Depositing and withdrawing money
    try:
        account.deposit(500)
        account.withdraw(200)
        
        # This will raise an error due to insufficient funds
        account.withdraw(2000)
    except ValueError as e:
        print(f" Heeloo Error: {e}")
    
    # Trying to access private attribute directly
    try:
        print(account.__balance)  # This will raise an AttributeError
    except AttributeError:
        print("Cannot access private attribute directly!")
    
    print("\n=== Employee Example ===")
    # Creating an employee
    employee = Employee("Alice Smith", 50000)
    
    # Using property decorators
    print(f"Employee name: {employee.name}")
    print(f"Current salary: ${employee.salary}")
    
    # Using the setter property
    employee.salary = 55000
    print(f"New salary: ${employee.salary}")
    
    # Trying to modify read-only property
    try:
        employee.name = "Bob Smith"  # This will raise an AttributeError
    except AttributeError:
        print("Cannot modify read-only attribute!")

"""
Key Concepts Demonstrated:
1. Data Hiding: Using private (__) and protected (_) attributes
2. Encapsulation Methods:
   - Traditional getter/setter methods
   - Property decorators (@property)
   - Read-only properties
3. Data Validation: Protecting object state through method validation
4. Access Control: Preventing direct access to attributes

Benefits of Encapsulation:
- Data Protection: Prevents accidental modification of attributes
- Data Validation: Ensures data integrity through controlled access
- Flexibility: Implementation can be changed without affecting the interface
- Maintainability: Easier to modify internal implementation without affecting other code
""" 