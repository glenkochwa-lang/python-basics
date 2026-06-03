employees = ['Patrick','Squidward','Eugene','Spongebob']
with open("C:/Users/glenk/Desktop/output.txt","w") as file:
    file.write("I like pizza\n")
    file.write("I like coding\n")
    for employee in employees:
        file.write(employee + '\n')
    print("Hello world\n")
    
