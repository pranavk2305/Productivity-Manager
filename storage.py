import csv
import os

DATA_FILE = "data/tasks.csv"

FIELDS = [
    "task_id",
    "title",
    "category",
    "priority",
    "deadline",
    "status",
    "created_date"
]


def initialize_storage():
    """Create the CSV file if it does not exist."""
    os.makedirs("data", exist_ok=True)

    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_tasks():
    """Load all tasks from the CSV file."""
    initialize_storage()

    with open(DATA_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def save_tasks(tasks):
    """Save all tasks to the CSV file."""
    initialize_storage()

    with open(DATA_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(tasks)
