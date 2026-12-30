# Polymorphism
# Subclass Overriding in a Loop
# Iterating over a collection of heterogeneous objects and processing them through a unified interface.

class Notification:
    def send(self, message):
        pass

class EmailNotification(Notification):
    def send(self, message):
        return f"Sending Email: {message}"

class SMSNotification(Notification):
    def send(self, message):
        return f"Sending SMS: {message}"

class PushNotification(Notification):
    def send(self, message):
        return f"Sending App Push: {message}"

# Polymorphic collection
channels = [EmailNotification(), SMSNotification(), PushNotification()]

for channel in channels:
    print(channel.send("Your OTP is 4829"))