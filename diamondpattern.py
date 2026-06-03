n = 5
for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()
n = 4
for x in range(n):
    for l in range(x, n):
        print("*", end=" ")
    print()

name = input("Name: ")
letters = 0
num = 0
for x in name:
    if x.isalpha:
        letters += 1
    elif x.isdigit:
        num += 1
    else:
        pass
print(f"Letters {letters}")
print(f"numbers {num}")