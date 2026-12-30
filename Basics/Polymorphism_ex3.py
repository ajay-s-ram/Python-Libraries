# Operator Overriding (Special Magic Methods)
# Using __add__, __str__, and __eq__ to give native Python operators polymorphic powers on custom objects.

class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Overloading the + operator
    def __add__(self, other):
        if isinstance(other, Vector2D):
            return Vector2D(self.x + other.x, self.y + other.y)
        return NotImplemented

    # Overloading equality ==
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    # String representation for print()
    def __str__(self):
        return f"Vector({self.x}, {self.y})"

# Usage
v1 = Vector2D(2, 4)
v2 = Vector2D(3, 1)

v3 = v1 + v2       # Triggers __add__
print(v3)          # Output: Vector(5, 5)
print(v1 == v2)    # Output: False (Triggers __eq__)