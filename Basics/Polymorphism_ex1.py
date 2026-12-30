# 3. Polymorphism
# Easy: Duck Typing with Functions
# Python treats objects polymorphically as long as they respond to the same method call.

class Cat():
    def sound(self):
        return "Meow"

class Dog():
    def sound(self):
        return "Woof"

def animal_sound(animal):
    print(animal.sound())

print(Cat().sound())  
print(Dog().sound())  