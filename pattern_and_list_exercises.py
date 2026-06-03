num = int(input("Enter number of rows: "))
for i in range(num):
    for j in range(i, num):
          print(' ',end=" ")
    for k in range(i+1):
         print("*", end=" ")
    print()

list = [1,2,3,4,5,6,7,8,9,10,11]
for i in list:
     if i % 2 != 0:
          i == 0
     else:
          print(i)
ls = []   
for x in range(10,200):
     if x % 7 == 0 and x % 5 == 0:
          ls.append(x)
print(ls)
