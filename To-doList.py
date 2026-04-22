tasks = []

try:
    file = open("tasks.txt", "r")
    for line in file:
        tasks.append(line.strip())
    file.close()
except:
    pass

while True:
    print("\n=== TO-DO LIST ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter new task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks found")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(tasks):
                print(i + 1, ".", t)

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to remove")
        else:
            for i, t in enumerate(tasks):
                print(i + 1, ".", t)

            num = int(input("Enter task number to remove: "))
            if 0 < num <= len(tasks):
                removed = tasks.pop(num - 1)
                print("Removed:", removed)
            else:
                print("Invalid number")

    elif choice == "4":
        file = open("tasks.txt", "w")
        for t in tasks:
            file.write(t + "\n")
        file.close()

        print("Tasks saved. Goodbye!")
        break

    else:
        print("Invalid choice")
