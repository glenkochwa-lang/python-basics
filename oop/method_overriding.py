#method overriding
class Animal():
    def speak(self):
        return ("----")
class Dog(Animal):
    def speak(self):
        return "Woof"
class Cat(Animal):
    def speak(self):
        return "Meow"
class Snake(Animal):
    pass
 
animals = [Dog(),Cat(),Snake()]
for a in animals:
    print(a.speak())