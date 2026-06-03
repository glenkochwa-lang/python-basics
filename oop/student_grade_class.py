class Student:
    def __init__(self,name):
        self.name = name
        self.marks = []
    def add(self,points):
        self.marks.append(points)
    def average(self):
        return sum(self.marks) / len(self.marks)
    def show(self):
        if self.average() >= 50:
            print("Pass")
        else:
            print("Fail")
s1 = Student("Allan")
s1.add(80)
s1.add(80)
s1.add(80)
print(s1.average())
s1.show()
class Inventory:
    def __init__(self,items):
        self.items = items
        