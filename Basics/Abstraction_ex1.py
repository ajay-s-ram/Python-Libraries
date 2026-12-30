# Abstraction
# Basic Abstract Base Class (ABC)
# Creating a fundamental contract that child classes must satisfy.

from abc import ABC, abstractmethod

class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        """Must be implemented by child classes."""
        pass

class Fan(Appliance):
    def turn_on(self):
        return "Fan blades spinning..."

# Usage
# unit = Appliance() # TypeError: Can't instantiate abstract class
fan = Fan()
print(fan.turn_on()) # Output: Fan blades spinning...