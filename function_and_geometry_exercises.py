def area(height, base):
    return (height * base) / 2
a = int(input("Enter the height: "))
b = int(input("Enter the base: "))
#print(area(a, b))
x = int(input(": "))
y= int(input(": "))
z = int(input(": "))
if x == y or y == z or x == z:
    print("sum = 0")
else:
    sum = x + y + z
    print(f"sum is {sum}")
first_num = int(input(": "))
last_num = int(input(": "))
sum = first_num + last_num
if sum in range(15, 21):
    print("sum is 20")
else:
    print(f"Sum is {sum}")