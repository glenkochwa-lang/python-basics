import json 
student = [{
    "name": "Gin",
    "age": 20,
    "occupation": "Cashier"},
           
    {"name" : "Jackie",
    "age" : 34,
    "occupation" : "Clerk"},
    {"name" : "Robinson",
    "age" : 22,
    "occupation" : "Manager"}
    
]
file_path = "C:/Users/glenk/Desktop/output.json"
with open(file_path,'r') as file:
    content = json.load(file)
    print(content)

content.extend(student)
with open(file_path,"w") as f:
    json.dump(content,f,indent=4)
    print("Added succesfully")