"""CS 19300 Final Project - CLI Task Manager."""


def add_task(tasks):
    """Prompt the user for a task title and add it to the list."""
    title = input("Enter task name: ").strip()
    if not title:
        print("Task name cannot be empty.")
        return
    tasks.append({"title": title, "done": False})
    print(f'Added task: "{title}"')


def view_tasks(tasks):
    """Display all tasks with their completion status."""
    if not tasks:
        print("No tasks yet.")
        return
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "x" if task["done"] else " "
        print(f"  {i}. [{status}] {task['title']}")


def main():
    """Run the main task manager loop."""
    tasks = []
    print("Welcome to Task Manager!")

    while True:
        print("\n1. Add task")
        print("2. View tasks")
        print("3. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
