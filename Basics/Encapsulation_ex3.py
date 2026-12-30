# Immutable State & Name Mangling Mechanics
# Using read-only properties combined with internal state tracking to create a secure audit log.class UserAccount:

class UserAccount:
    def __init__(self, username, password_hash):
        self.username = username
        self.__password_hash = password_hash  # Strictly private
        self.__login_attempts = 0            # Internal counter

    @property
    def is_locked(self):
        """Read-only property (no setter defined)."""
        return self.__login_attempts >= 3

    def authenticate(self, provided_hash):
        if self.is_locked:
            return "Account locked. Contact support."

        if provided_hash == self.__password_hash:
            self.__login_attempts = 0
            return "Access granted!"
        else:
            self.__login_attempts += 1
            return f"Invalid credentials. Attempts left: {3 - self.__login_attempts}"

# Usage
user = UserAccount("john_doe", "hashed_secret_123")
print(user.authenticate("wrong_pass"))  # Attempts left: 2
print(user.authenticate("wrong_pass"))  # Attempts left: 1
print(user.authenticate("wrong_pass"))  # Account locked.

# Demonstrating true read-only nature
# user.is_locked = False                # AttributeError: can't set attribute