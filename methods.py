class Students:
    count = 0
    Total_gpa = 0
    def __init__(self,name, gpa):
        self.name = name
        self.gpa = gpa
        Students.count += 1
        Students.Total_gpa += gpa
    def get_info(self):
        print(f"{self.name} {self.gpa}")
    @classmethod
    def get_count(cls):
        return f"Total no of students in class: {cls.count}"
    @classmethod
    def totals(cls):
        return cls.Total_gpa
    @classmethod
    def average(cls):
        return cls.Total_gpa / cls.count
    
        
    
std1 = Students("Glen", 80)
std2 = Students("Gson", 90)
std3 = Students("Ray", 85)
print(Students.get_count())
print(Students.totals())
print(Students.average())
        
        