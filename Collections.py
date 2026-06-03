from collections import Counter,namedtuple
a = "aaaaabbbbcccdde"
my_count = Counter(a)
#print(my_count)
#print(my_count.items()) # gives key values pairs
#print(my_count.values())
#print(my_count.keys())
#print(my_count.most_common(1)) 
b = "lkseropewdssafsdfafkpwe"
counter = Counter(b)
#print(counter.most_common(3))
 
names = {
    'Alice' : 'Blue',
    'Bob' : 'Green',
    'Carol' : 'Red'
}
names['Eve'] = 'Yellow'
for key, values in names.items():
    print(f"{key} : {values}")


    
  
