import json
employees = {
    'name': 'Spogebob',
    'age':  20,
    'Position': 'Cook',
    #location': 'Rock'
}
with open("example.json",'w') as file:
    person = json.dump(employees, file, indent=4)
    
#person = {
    #"name": "Asabeneh",
    #"country": "Finland",
    #"city": "Helsinki",
    #"skills": ["JavaScrip", "React", "Python"]
#}
# let's convert it to  json
#person_json = json.dumps(person, indent=4) # indent could be 2, 4, 8. It beautifies the json
#print(type(person_json))
#print(person_json)
    