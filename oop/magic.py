class Book():
    def __init__(self,title,author):
        self.title = title
        self.author = author
    def __str__(self):
        return f"'{self.title}' by {self.author}"

book1 = Book('The Hobbit','J.C. Alvin')
book2 = Book('Memories Lost', 'Kamau Njigi')
book3 = Book('Silent song','John Fred')

#print(book1)
        
class Counter:
    def __init__(self):
        self.count = 1
    def count_up(self):
        self.count += 1
    def count_down(self):
        self.count -= 1
    def __str__(self):
        return f"Count = {self.count}"
    def __add__(self, other):
        return f"{self.count} + {other.count}"
count1 = Counter()
count2 = Counter()
count1.count_up()
count2.count_up()
#print(count1, count2)
#print(count1 + count2)
 
class Car:
    def __init__(self,make,model,year):
        self.make = make
        self.model = model
        self.year = year
    #def __str__(self):
        #return f"{self.year} {self.make} {self.model}"
    def __repr__(self):
        return f"Car({self.model = } {self.year = } {self.make = })"

        
        
car = Car('Toyota','Corolla',2000)
print(repr(car))
