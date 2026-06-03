n = int(input("Enter no of rows: "))
for rows in range(1, n+1):
    for columns in range(1,rows+1):
        print("*", end=" ")
    print()


w = int(input("Choose range: "))
for i in range(w):
    for j in range(i, w):
        print("*", end=" ")
    print()
    