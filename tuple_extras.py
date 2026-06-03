cars = ('Audi','Ford','Chevrolet','Bugati','Ferrari','Bmw')
car1,car2,*car3 = cars
print(car3)
tuplex = (1, 2, 3, 4, 5)
tuplex = tuplex + (6, 7, 8, 9)
print(tuplex)
s = ''.join(str(x) for x in tuplex)
print(s)
tup = ('e', 'x', 'e', 'r', 'c', 'i', 's', 'e', 's')
ste = ''
for i in tup:
    ste += i
print(ste)
tuple = (1,2,3,4,5,6,4,8,4)
count = tuple.count(4)
print(count)
print(tuple.index(4))
print(tuple[::-1])

