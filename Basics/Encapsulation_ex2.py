# Pythonic @property with Data Validation
# Using decorators to enforce valid input (preventing negative balances or invalid ages).

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    @property
    def get_salary(self):
        return self.__salary
    
    @get_salary.setter
    def set_salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative.")
        self.__salary = value

emp = Employee("John Doe", 50000)
print(emp.get_salary)  # Output: 50000