d = {'Red': 1, 'Green': 2, 'Blue': 3, 'White' : 4}
#d['Violet'] = 5
#d.update({'Purple': 5})
#key =d.keys()
#print(key)
#value =d.values()
#print(value)
#item = d.items()
#print(item)
#for key, value in d.items():
    #print(key, value)
d = {}
n = int(input("Enter a number: "))
for i in range(1, n+1):
    d[i] = i * i
print(d)
#y = sum(d.values())
#print(y)
de =d.pop('Red')
print(de)