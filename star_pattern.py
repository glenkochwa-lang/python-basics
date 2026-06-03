n = 5 
for i in range(n):
    for j in range(i,n):
        print(" ")
        for x in range(n):
             for k in range(x+1):
               print("*",end=" ")
             print()