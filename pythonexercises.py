pi = 3.1423
radius = int(input("Enter the radius: "))
area = pi * (radius ** 2)
#print(area)

#first_name = input("Enter first name: ")
#last_name = input("Enter last name: ")
#print(f"Hello {last_name}  {first_name}")
#numbers = input("Enter num separated by commas: ")
#lip = numbers.split(",")
##print(f"list: {lip}")
#tuple1 = tuple(lip)
#print(f"Tuple: {tuple1}")
#filename = input("Enter filename: ")
#file_extension = filename.split(".")
#print(file_extension[-1])
#colors = ["Red", "Black", "Purple", "Violet"]
#print(colors[0], colors[-1])
list = ['2','4','6','4','5']
string = ""
for i in list:
    string += i

print(string)
color1 = set(["Black", "Red","White", "Blue"])
color2 = set(["Black", "Orange", "Green"])
print(color2.difference(color1))
print(color1.difference(color2))
