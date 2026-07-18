my_tasks = []
print(" FIRST INTERNSHIP TASK (TO-DO LIST)")


choice = "0"
while choice != "3":
    print("\n1. Add Task")
    print(f"2. View Tasks ({len(my_tasks)} tasks total)")
    print("3. Exit")
    
    choice = input("Enter your choice (1, 2, or 3): ")
    
    if choice == "1":
        new_task = input("Enter the task description: ")
        my_tasks.append(new_task)
        print("Task added!")
        
    elif choice == "2":
        print("\nYour Current Tasks:")
        for task in my_tasks:
            print("- " + task)
            
    elif choice == "3":
        print("Goodbye!")
        
    else:
        print("Invalid choice. Please pick 1, 2, or 3.")