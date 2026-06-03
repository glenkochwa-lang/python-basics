class Robot:
    def __init__(self,name, color, weight):
        self.name = name
        self.color = color
        self.weight = weight
    def introduce(self):
        print(f"My name is {self.name} and  color is {self.color} and i weigh {self.weight}")

first = Robot("Tom", 'red', 30)
print(first.name)
first.introduce()
        