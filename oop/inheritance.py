class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True
    def eat(self):
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is sleeping")
    def walk(self):
        print(f"{self.name} is walking")
class Dog(Animal):
    def speak(self):
        print("WOOF")
        print(f"{self.name} is Woofing")
class Cat(Animal):
    def speak(self):
        print("MEOW")
        print(f"{self.name} is Meowing")
class Mouse(Animal):
    def speak(self):
        print("SQUEK")
        print(f"{self.name} is Squeking")
    
dog = Dog("Rex")
cat = Cat("Militia")
mouse = Mouse("Jerry")

print(dog.sleep())
print(dog.is_alive)
dog.speak()
cat.speak()
mouse.speak()
