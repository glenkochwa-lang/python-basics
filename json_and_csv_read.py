import json
import csv
file_path = "C:/Users/glenk/Desktop/output.json"
with open(file_path,'r') as file:
    content = json.load(file)
    print(content)
file_path = "C:/Users/glenk/Desktop/output.csv"
with open(file_path,'r') as f:
    detail = csv.reader(f)
    #for key in detail:
        #print(key)