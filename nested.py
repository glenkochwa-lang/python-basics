#for x in range(2):
    #for y in range(2):
        #for z in range(2):
            #for w in range(2):
                #print(f"({x}, {y}, {z})")
list1 = [1,2,3,4,5,4,3,2]
#max = list1[0]
#for x in (list1):
    #if x > max:
        #max = x
#print(f"The largest number is {x}")        
    
uniques = []
for n in list1:
    if n not in uniques:
        uniques.append(n)

print(uniques)

lip = [1,2,3,4,5]
symbol = input(": ")
for i in lip:
    print(symbol * i)


print()
