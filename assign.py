tasks = []
playing = True
while playing:
 def to_do_list():
    print("1: View tasks")
    print("2: Add tasks")
    print("3:Remove tasks")
    print("4: Exit ")
    choice = int(input(": "))
    if choice == 1:
        for i in tasks:
            print(i)
    elif choice == 2:
        add_task = input("Add your tasks: ")
        if add_task not in tasks:
          tasks.append(add_task)
    elif choice == 3:
        remove_task = input("Remove a task: ")
        if remove_task in tasks:
            tasks.remove(remove_task)
    elif choice == 4:
        exit()
        
    else:
        print("Invalid choice")
to_do_list()


