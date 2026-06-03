import csv
employees = [
    ['Name', 'Age', 'Job'],
    ['Spongebob', 30, 'Cook'],
    ['Sandy', 40, 'Scientist'],
    ['Patrick', 24, 'Waiter']
]
    
file_path = 'C:/Users/glenk/Desktop/output.csv'
with open(file_path,'a',newline='') as file:
    writer = csv.writer(file)
    for row in employees:
        writer.writerow(row)
    print(f"Csv file '{file_path}' was created")