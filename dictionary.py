customer ={
    'name': 'Gson',
    'age': 30,
    'phone_num': 12345

}   
#print(customer.get('name'))
#print(customer.update())
#print(f" name = {customer['name']}")
#for key,value in customer.items():
    #print(key, value)
def greet(name):
    
    print(f"Hello {name}")
a = input("Enter name: ")
# greet(a)

def add(jina='Glen'):
    print(f"Hello {jina}")

#add()
c =0
def num(*numbers):
    for i in numbers:
        c = c + i
        print(c)
num(1,2,3)
