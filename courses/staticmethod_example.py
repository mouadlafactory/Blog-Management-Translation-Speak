
"""
Simple example demonstrating @staticmethod decorator in Python

@staticmethod is used when:
1. We need a utility function that doesn't need access to class or instance data
2. We want to organize helper functions logically within a class
3. The method's functionality is related to the class but independent of class/instance state
"""

class MathOperations:
    # Class variable
    operation_count = 0
    
    def __init__(self, value):
        self.value = value
    
    # Regular instance method (needs self)
    def double(self):
        MathOperations.operation_count += 1
        return self.value * 2
    
    # Class method (needs cls)
    @classmethod
    def get_operation_count(cls):
        return cls.operation_count
    
    # Static methods - utility functions that don't need self or cls
    @staticmethod
    def is_positive(number):
        """Check if a number is positive"""
        return number > 0
    
    @staticmethod
    def is_even(number):
        """Check if a number is even"""
        return number % 2 == 0
    
    @staticmethod
    def calculate_average(numbers):
        """Calculate average of numbers"""
        if not numbers:
            return 0
        return sum(numbers) / len(numbers)


class DateValidator:
    @staticmethod
    def is_valid_date(year, month, day):
        """Validate if a date is possible"""
        if not (isinstance(year, int) and isinstance(month, int) and isinstance(day, int)):
            return False
        
        if year < 1900 or year > 2100:  # reasonable range
            return False
        
        if month < 1 or month > 12:
            return False
        
        # Simple month length validation
        if month in [4, 6, 9, 11] and day > 30:
            return False
        elif month == 2:
            # Simple leap year check
            is_leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
            if (is_leap and day > 29) or (not is_leap and day > 28):
                return False
        elif day > 31:
            return False
        
        if day < 1:
            return False
        
        return True
    
    @staticmethod
    def get_days_in_month(year, month):
        """Get number of days in a month"""
        if month in [4, 6, 9, 11]:
            return 30
        elif month == 2:
            if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
                return 29
            return 28
        else:
            return 31


# Example usage
if __name__ == "__main__":
    print("=== Math Operations Example ===")
    # Using static methods directly from class
    numbers = [1, -5, 10, -2, 7]
    print("Numbers:", numbers)
    print("Positive numbers:", [n for n in numbers if MathOperations.is_positive(n)])
    print("Even numbers:", [n for n in numbers if MathOperations.is_even(n)])
    print(f"Average: {MathOperations.calculate_average(numbers)}")
    
    # Using with instance
    math_ops = MathOperations(5)
    print(f"\nDouble of {math_ops.value}: {math_ops.double()}")
    print(f"Operation count: {MathOperations.get_operation_count()}")
    
    print("\n=== Date Validation Example ===")
    # Test some dates
    test_dates = [
        (2024, 2, 29),  # Valid (leap year)
        (2023, 2, 29),  # Invalid (not leap year)
        (2024, 4, 31),  # Invalid (April has 30 days)
        (2024, 12, 31), # Valid
        (2024, 13, 1),  # Invalid month
    ]
    
    for year, month, day in test_dates:
        is_valid = DateValidator.is_valid_date(year, month, day)
        days_in_month = DateValidator.get_days_in_month(year, month) if month <= 12 else "Invalid"
        print(f"Date {year}-{month}-{day}:")
        print(f"  Valid: {is_valid}")
        print(f"  Days in month: {days_in_month}")


"""
Key Points About @staticmethod:

1. Purpose:
   - Utility functions that don't need class or instance data
   - Helper methods that are logically related to the class
   - Independent of class and instance state

2. Characteristics:
   - Don't receive automatic first argument (no self or cls)
   - Can't access or modify class state directly
   - Can be called on class or instance
   - Don't need to create instance to use them

3. When to Use:
   - For utility functions related to class purpose
   - When function doesn't need access to class/instance attributes
   - To organize helper functions logically within a class

4. Comparison with Other Methods:
   Regular Method:
   - First arg: self (instance)
   - Can access/modify instance state
   - Needs instance to call

   Class Method:
   - First arg: cls (class)
   - Can access/modify class state
   - Can create instances
   - Supports inheritance

   Static Method:
   - No automatic first arg
   - Can't access instance or class state directly
   - Completely independent
   - Just a regular function organized in class

5. Benefits:
   - Better code organization
   - Namespace management
   - Clear indication that method is independent
   - Can be used without instantiation
""" 