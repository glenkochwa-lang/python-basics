import time
def kwargs(name, age):
    print(f"Happy birthday {name}")
    print(f"You are {age} years old")
    print()

kwargs("Glen", 20)

def count(end ,start=0,): 
    for x in range(start, end+1):
     print(x)
     time.sleep(1)
    
count(5)

def print_adress(**kwargs):
   for key, value in kwargs.items():
      print(key +":" + value)
   print("Done")

print_adress(street='fake street', city='Michigan', country= 'Usa',phone='12345')