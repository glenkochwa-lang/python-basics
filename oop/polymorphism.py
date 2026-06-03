class Cart():
    def __init__(self):
            self.items = []
    def add_items(self,stuff):
        print(self.items.append(stuff))
    def remove_item(self,item):
        for item in self.items:
            if item in self.items:
                self.items.remove(item)
    
cart = Cart() 
cart.add_items('Bread')
cart.add_items("Papaya")
cart.add_items("Guava")
cart.add_items('Orange')
for item in cart.items:
    print(item)
   
cart.remove_item('Bread')
for item in cart.items:
    print(item)       