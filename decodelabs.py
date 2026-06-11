tasks_list = []
while True:
    print("--- TO-DO LIST PROGRAM ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")
    

    choice = input("Enter your choice (1, 2, or 3): ")
    if choice=="1":
        new_task=input("Enter the task description: ")
        tasks_list.append(new_task)
        print("Task added successfully!")
        print("")
    elif choice == "2":
        print("--- Your Current Tasks ---")
        if len(tasks_list) == 0:
            print("Your list is empty!")
        else:
            for i in range(len(tasks_list)):
                task_number = i + 1
                print(str(task_number) + ". " + tasks_list[i])
        print("")
    elif choice == "3":
        print("see you later!")
        break
    else:
        print("Invalid choice! Please select 1, 2, or 3.")
        print("")