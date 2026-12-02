from services.task_service import addtask,viewtasks,marktask,deletetask

while True:
    print("---Task Manager---")
    print("1. Add Task")
    print("2. View Task")
    print("3. Mark Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = input("Enter you Choice: ")

    if choice == "1":
        title = input("Enter the task title: ")
        addtask(title)
    elif choice == "2":
        viewtasks()
    elif choice == "3":
        tasknumber = int(input("Enter the number: "))
        marktask(tasknumber)  
    elif choice == "4":
        tasknumber = int(input("Enter the number: "))
        deletetask(tasknumber)  
    elif choice == "5":
        print("Exiting----")
        exit(0)
    else:
        print("Invalid choice")
