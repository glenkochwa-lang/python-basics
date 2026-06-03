#d = {'Red': 1, 'Green': 2, 'Blue': 3, 'White' : 4}
#d.clear() #clear entire dictionary
#q = d.get("Red")
#q = d.items() Output both key and value
#q = d.popitem() leaves the last item in the dict
#for color_key in d.items():
    #print(color_key)
dic1={1:10, 2:20}
dic2={3:30, 4:40}
dic3={5:50,6:60}
d = {}
for i in (dic1,dic2,dic3):
    d.update(i)
print(d)