tasks = []


def add_task():
    task = input("Enter task: ").strip()
    if task:
        tasks.append({"name": task, "done": False})
        print("Task added.")
    else:
        print("Task cannot be empty.")


def view_tasks():
    if not tasks:
        print("No tasks yet.")
        return

    print("\nYour tasks:")
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Pending"
        print(f"{index}. {task['name']} - {status}")


def mark_done():
    view_tasks()
    if not tasks:
        return

    try:
        number = int(input("Enter task number to mark done: "))
        tasks[number - 1]["done"] = True
        print("Task marked as done.")
    except (ValueError, IndexError):
        print("Please enter a correct task number.")


def delete_task():
    view_tasks()
    if not tasks:
        return

    try:
        number = int(input("Enter task number to delete: "))
        removed = tasks.pop(number - 1)
        print(f"Deleted: {removed['name']}")
    except (ValueError, IndexError):
        print("Please enter a correct task number.")


while True:
    print("\nStudent Task Manager")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark task done")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Please enter a number from 1 to 5.")
