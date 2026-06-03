list1 = [1,2,3,4,5,6]
list2 = [7,8,9,0,1]
list1.reverse()
list1.extend(list2)
print(list1)
li = []
for i in list1:
    if i not in li:
        li.append(i)
print(li)

#for x in list1:
    #for j in list2:
        #if x == j:
            #print("True")


#print(list1[::-1])      
#dif = list(set(list1) - set(list2))
#print(dif)
#str_numbers = [str(num) for num in list1 ]
#print(str_numbers)
