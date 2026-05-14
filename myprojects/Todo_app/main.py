# Simple Command-Line To-Do List

def show_menu():
    print("\n==== TO-DO LIST ====")
    print("1. View tasks")
    print("2. Add task")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet. Add your first task!")
        return

    print("\nYour tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "[x]" if task["done"] else "[ ]"
        print(f"{i}. {status} {task['title']}")

def add_task(tasks):
    title = input("\nEnter task description: ").strip()
    if not title:
        print("Task cannot be empty.")
        return
    tasks.append({"title": title, "done": False})
    print(f"Added task: {title}")

def mark_task_done(tasks):
    if not tasks:
        print("\nNo tasks to mark as done.")
        return

    show_tasks(tasks)
    try:
        index = int(input("\nEnter task number to mark as done: "))
        if 1 <= index <= len(tasks):
            tasks[index - 1]["done"] = True
            print(f"Marked as done: {tasks[index - 1]['title']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task(tasks):
    if not tasks:
        print("\nNo tasks to delete.")
        return

    show_tasks(tasks)
    try:
        index = int(input("\nEnter task number to delete: "))
        if 1 <= index <= len(tasks):
            removed = tasks.pop(index - 1)
            print(f"Deleted task: {removed['title']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    tasks = []
    while True:
        show_menu()
        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_task_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice. Please select 1-5.")

if __name__ == "__main__":
    main()