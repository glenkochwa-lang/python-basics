n = set((1,2,3,4))
#lop = [x for x in n]
#print(lop)
n.add('apple')
n.update([9,8,'blue']) 
#n.pop()#removes the any random  element
n.remove(4) # removes the specified one and shows error if element not found
#n.discard(5)# no error if no element
print(n)
#Intersection
setx = set(["green", "blue"])
sety = set(["blue", "yellow"])
setz = setx & sety #intersection
sep = setx | sety # union
dif = setx - sety #difference
print(setz)
print(sep)
print(dif)
