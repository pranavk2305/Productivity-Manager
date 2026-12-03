from storage import initialize_storage
from task_manager import (
    add_task,
    display_tasks,
    update_task,
    delete_task,
    search_tasks
)
from analytics import analyze_productivity


def main():
    initialize_storage()

    while True:
        print("\n========== PRODUCTIVITY MANAGER ==========")
        print("1. Add Task")
        print("2. Display Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Search Tasks")
        print("6. Exit")
        print("7. Productivity Analysis")
        print("==========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            display_tasks()

        elif choice == "3":
            update_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            search_tasks()

        elif choice == "6":
            print("Thank you for using Productivity Manager!")
            break

        elif choice == "7":
            analyze_productivity()

        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
