import json
Details  = {
    'name' : 'Spongebob',
    'age' : 33,
    'occupation' : 'Cook'
}
filepath = 'C:\\Users\\glenk\\Desktop\\output.json'
with open(filepath,'w') as file:
    json.dump(Details,file, indent=4)
    print(f"json file {filepath} was created")
    
    