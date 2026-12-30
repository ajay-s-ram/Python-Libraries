#Encapsulation
# Basic Private Attributes & Getter
# Simple class where an attribute is kept private (__balance) and accessed via a plain method.

class Wallet:
    def __init__(self, owner, cash):
        self.owner = owner
        self.__cash = cash  # Private attribute

    def get_balance(self):
        return f"{self.owner} has ${self.__cash} in their wallet."

# Usage
my_wallet = Wallet("Alex", 100)
print(my_wallet.get_balance())  # Output: Alex has $100 in their wallet.
# print(my_wallet.__cash)      # AttributeErrors: Private attribute!