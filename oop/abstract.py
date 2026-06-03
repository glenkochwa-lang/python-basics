from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def go(self):
        pass
    @abstractmethod
    def stop(self):
        pass
class Car(Vehicle):
    def go(self):
        print("you are driving")
        
    def stop(self):
        print("You stopped the car")
class Boat(Vehicle):
    def go(self):
        print("You can sail")
    def stop(self):
        print("Tou can stop")

boat = Boat()
boat.go()
boat.stop()
car = Car()
car.go()
car.stop() 
