import os
#pwd = input("Enter your password: ")
#account = input("Enter account name: ")
#with open('password.txt','a') as f:
    #f.write(f'{account} {pwd} \n')
    #print("Hello there\n")
    
#f = open("password.txt", "r")
#txt = f.read()
#print(txt)
#f.close()
#with open("password.txt", "w") as handle:
    #handle.write("I am learning file handling in python\n")
    #handle.write("This is programming ")
    
    
with open("new.txt","w") as f:
    f.write("This is a new file\n")
    f.write("This is second line\n") 
    
with open("new.txt","r") as file:
    #container = file.read() # reads the line as one string
    #container = file.readline() # reads one line at a time
    container = file.readlines() # reads as list of lines
    print(container)   
    
if os.path.exists("password.txt"):
    os.remove("password.txt")
else:
    print("File doesn't exixt")
    