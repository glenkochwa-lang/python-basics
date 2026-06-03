
class Car:
    def __init__(self,model,year,for_sale,color):
        self.model = model
        self.year = year
        self.for_sale = for_sale
        self.color = color 
    
    def drive(self):
        print(f"You drive the {self.color} {self.model}")
    
    def stop(self):
        print(f'You stop the {self.color} {self.model}')
    def describe(self):
        print(f"{self.year} {self.color} {self.model}")

car1 = Car('Bmw',2025,True,'Blue') 
car2 = Car('Chevrolet',2025,False,'Red')
car3 = Car("Rat",2025,True,'Pink')



car1.drive()
car1.stop()
car1.describe()
car2.describe()