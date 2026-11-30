tasks = []

while True:
    print("\n1. Add  2. View  3. Complete  4. Delete  5. Exit")
    choice = input("Choose (1-5): ")

    if choice == "1":
        tasks.append(input("Enter task: ") + " [Pending]")
    elif choice == "2":
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
    elif choice == "3":
        idx = int(input("Task number to complete: ")) - 1
        tasks[idx] = tasks[idx].replace("[Pending]", "[Done]")
    elif choice == "4":
        tasks.pop(int(input("Task number to delete: ")) - 1)
    elif choice == "5":
        break
    else:
        print("Invalid choice!")
