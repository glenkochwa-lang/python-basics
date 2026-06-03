name = "Jenny"
for i in name:
    print(i, end='')
print()

lis = [1,2,3,4,5,6,7]
unique = []
for l in lis:
    square = l ** 2
    if square not in unique:
        unique.append(square)
print(unique, end=" ")
print()
numbers = []
user = input("Type some numbers separated by space: ")
for i in user:
    print(i, end=" ")
print()
#print(f"Hello {user} welcome to python")
for i in range(0,20, 2):
    print(i,end=" ")
print()
num = int(input(": "))
for i in range(1, 11):
    print(num * i, end=" ")
print()
i = 5
while i >= 1:
    print(i, end=" ")
    i -= 1 