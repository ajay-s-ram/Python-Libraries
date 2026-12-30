# Multiple Inheritance & Method Resolution Order (MRO)
# Combining features from two distinct classes into a single child class.

class Camera:
    def __init__(self, resolution):
        self.resolution = resolution

    def take_photo(self):
        return f"Photo taken in {self.resolution} MP"

class Phone:
    def __init__(self, phone_number):
        self.phone_number = phone_number

    def make_call(self, target_number):
        return f"Calling {target_number} from {self.phone_number}"

# Multiple Inheritance
class SmartPhone(Phone, Camera):
    def __init__(self, phone_number, resolution, model):
        # Explicit initialization for multiple parents
        Phone.__init__(self, phone_number)
        Camera.__init__(self, resolution)
        self.model = model

# Usage
device = SmartPhone("+123456789", 108, "Galaxy S Ultra")
print(device.make_call("+987654321")) # Phone capability
print(device.take_photo())            # Camera capability
