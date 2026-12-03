from datetime import datetime
from storage import load_tasks, save_tasks


CATEGORIES = ["Study", "Personal", "Work", "Project", "Other"]
PRIORITIES = ["High", "Medium", "Low"]


def add_task():
    tasks = load_tasks()

    title = input("Enter task title: ").strip()
    if not title:
        print("Error: Task title cannot be empty.")
        return

    print("Categories:", ", ".join(CATEGORIES))
    category = input("Enter category: ").strip().title()
    if category not in CATEGORIES:
        print("Invalid category.")
        return

    priority = input("Enter priority (High/Medium/Low): ").strip().title()
    if priority not in PRIORITIES:
        print("Invalid priority.")
        return

    deadline = input("Enter deadline (YYYY-MM-DD): ").strip()
    try:
        datetime.strptime(deadline, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format.")
        return

    task_id = max((int(t["task_id"]) for t in tasks), default=0) + 1

    task = {
        "task_id": str(task_id),
        "title": title,
        "category": category,
        "priority": priority,
        "deadline": deadline,
        "status": "Pending",
        "created_date": datetime.now().strftime("%Y-%m-%d")
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added successfully! ID: {task_id}")


def display_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\n--- TASK LIST ---")
    for task in tasks:
        print(
            f"ID: {task['task_id']} | {task['title']} | "
            f"{task['category']} | {task['priority']} | "
            f"{task['deadline']} | {task['status']}"
        )


def update_task():
    tasks = load_tasks()
    task_id = input("Enter task ID to update: ").strip()

    for task in tasks:
        if task["task_id"] == task_id:
            print("1. Update title")
            print("2. Mark as completed")
            choice = input("Choose: ").strip()

            if choice == "1":
                title = input("New title: ").strip()
                if title:
                    task["title"] = title
                else:
                    print("Title cannot be empty.")
                    return
            elif choice == "2":
                task["status"] = "Completed"
            else:
                print("Invalid choice.")
                return

            save_tasks(tasks)
            print("Task updated successfully.")
            return

    print("Task not found.")


def delete_task():
    tasks = load_tasks()
    task_id = input("Enter task ID to delete: ").strip()

    updated_tasks = [task for task in tasks if task["task_id"] != task_id]

    if len(updated_tasks) == len(tasks):
        print("Task not found.")
        return

    save_tasks(updated_tasks)
    print("Task deleted successfully.")


def search_tasks():
    tasks = load_tasks()
    query = input("Enter title or category to search: ").strip().lower()

    if not query:
        print("Search cannot be empty.")
        return

    results = [
        task for task in tasks
        if query in task["title"].lower()
        or query in task["category"].lower()
    ]

    if results:
        for task in results:
            print(task)
    else:
        print("No matching tasks found.")
