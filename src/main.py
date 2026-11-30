"""CS 19300 Final Project - CLI Task Manager."""

import json
import os

DATA_FILE = "tasks.json"
PRIORITY_ORDER = {"high": 1, "medium": 2, "low": 3}


def load_tasks():
    """Load tasks from the local JSON file if it exists."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read tasks.json. Starting with an empty list.")
        return []


def save_tasks(tasks):
    """Save the current list of tasks to the local JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def add_task(tasks):
    """Prompt the user for a task title, priority, and optional due date."""
    title = input("Enter task name: ").strip()
    if not title:
        print("Task name cannot be empty.")
        return

    priority = input("Priority (high / medium / low) [default: medium]: ").strip().lower()
    if priority not in PRIORITY_ORDER:
        priority = "medium"

    due_date = input("Due date (e.g. 2026-12-05, or press Return to skip): ").strip()
    if not due_date:
        due_date = "None"

    tasks.append({
        "title": title,
        "done": False,
        "priority": priority,
        "due_date": due_date,
    })
    save_tasks(tasks)
    print(f'Added task: "{title}" [{priority.upper()}, Due: {due_date}]')


def view_tasks(tasks, sort_by_priority=False):
    """Display all tasks with status, priority, and due date."""
    if not tasks:
        print("No tasks yet.")
        return

    display_list = tasks
    if sort_by_priority:
        display_list = sorted(
            tasks,
            key=lambda t: PRIORITY_ORDER.get(t.get("priority", "medium"), 2),
        )
        print("\nYour Tasks (Sorted by Priority):")
    else:
        print("\nYour Tasks:")

    for i, task in enumerate(display_list, start=1):
        status = "x" if task.get("done") else " "
        priority = task.get("priority", "medium").upper()
        due_date = task.get("due_date", "None")
        print(f"  {i}. [{status}] [{priority}] {task['title']} (Due: {due_date})")


def get_task_number(tasks, action):
    """Ask the user for a valid task number and return its 0-based index."""
    view_tasks(tasks)
    if not tasks:
        return None
    try:
        num = int(input(f"Enter task number to {action}: ").strip())
        if 1 <= num <= len(tasks):
            return num - 1
        print(f"Please enter a number between 1 and {len(tasks)}.")
    except ValueError:
        print("Invalid input. Please enter a number.")
    return None


def complete_task(tasks):
    """Mark a chosen task as completed."""
    index = get_task_number(tasks, "complete")
    if index is not None:
        tasks[index]["done"] = True
        save_tasks(tasks)
        print(f'Completed: "{tasks[index]["title"]}"')


def delete_task(tasks):
    """Remove a chosen task from the list."""
    index = get_task_number(tasks, "delete")
    if index is not None:
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f'Deleted: "{removed["title"]}"')


def main():
    """Run the main task manager loop."""
    tasks = load_tasks()
    print("Welcome to Task Manager!")

    while True:
        print("\n1. Add task")
        print("2. View tasks")
        print("3. View tasks by priority")
        print("4. Complete task")
        print("5. Delete task")
        print("6. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            view_tasks(tasks, sort_by_priority=True)
        elif choice == "4":
            complete_task(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
