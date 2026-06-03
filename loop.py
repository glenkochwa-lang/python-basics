def to_do_list():
    tasks = []
    print("1: Add task")
    print("2: Remove task")
    print("3: View task")
    print("4: Exit")
    while True:

        choice = (input("Choose a number: "))
        if choice == '1':
           task = input("Add some task: ")
           tasks.append(task)
        elif choice == "2":
             task = input("Enter a task to delete: ")
             if task in tasks:
               tasks.remove(task)
             else:
               print("Task not found")
        elif choice == '3':
          for task in tasks:
            print(task)
        elif choice == '4':
         quit()
        else:
          print("Invalid option")

to_do_list()
import random
print("Password generator")
task = ''
char = 'qwertyuiopasdfghjklzxcvbnm1234567890@#$%^&'
for i in range(16):
   task = random.choice(char)
print(task)   