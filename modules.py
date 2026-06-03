print(bin(100))
print(chr(100))
print(chr(1000))
empty_dict = dict() # used to create a dictionary
print(empty_dict)
names = ['cat', 'dog']
#print(dir(names))
print(divmod(12,5)) 
abba = ['Glen', 'Gson', 'Eunice', 'David']
enumeration = enumerate(abba) # creates q key value pair 
print(list(enumeration))
names:list[str] = ['James', 'John','Justin','Jahongo', 'Allan',' Alfred']
def startswith_j(name):
    return names[0] == 'J'
j_names = filter(startswith_j, names)
print(list(j_names))
