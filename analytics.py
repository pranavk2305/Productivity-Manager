
import os
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "data/tasks.csv"
CHART_DIR = "charts"


def analyze_productivity():
    try:
        if not os.path.exists(DATA_FILE):
            print("Task data file not found.")
            return

        df = pd.read_csv(DATA_FILE)

        if df.empty:
            print("No tasks available for analysis.")
            return

        today = pd.Timestamp.today().normalize()
        df["deadline"] = pd.to_datetime(df["deadline"], errors="coerce")

        total = len(df)
        completed = (df["status"] == "Completed").sum()
        pending = (df["status"] == "Pending").sum()

        overdue = (
            (df["status"] == "Pending") &
            (df["deadline"] < today)
        ).sum()

        completion_rate = (completed / total) * 100

        print("\n===== PRODUCTIVITY REPORT =====")
        print("Total Tasks:", total)
        print("Completed Tasks:", completed)
        print("Pending Tasks:", pending)
        print("Overdue Tasks:", overdue)
        print(f"Completion Rate: {completion_rate:.2f}%")

        print("\n===== CATEGORY-WISE TASKS =====")
        print(df["category"].value_counts())

        print("\n===== PRIORITY-WISE TASKS =====")
        print(df["priority"].value_counts())

        os.makedirs(CHART_DIR, exist_ok=True)

        # Chart 1: Completion status
        status_counts = df["status"].value_counts()
        status_counts.plot(kind="pie", autopct="%1.1f%%")
        plt.title("Task Completion Status")
        plt.ylabel("")
        plt.tight_layout()
        plt.savefig(f"{CHART_DIR}/task_status.png")
        plt.close()

        # Chart 2: Category analysis
        df["category"].value_counts().plot(kind="bar")
        plt.title("Tasks by Category")
        plt.xlabel("Category")
        plt.ylabel("Number of Tasks")
        plt.tight_layout()
        plt.savefig(f"{CHART_DIR}/category_analysis.png")
        plt.close()

        # Chart 3: Priority analysis
        priority_order = ["High", "Medium", "Low"]
        df["priority"].value_counts().reindex(
            priority_order, fill_value=0
        ).plot(kind="bar")

        plt.title("Tasks by Priority")
        plt.xlabel("Priority")
        plt.ylabel("Number of Tasks")
        plt.tight_layout()
        plt.savefig(f"{CHART_DIR}/priority_analysis.png")
        plt.close()

        print("\nCharts generated successfully in the charts folder.")

    except (OSError, ValueError, KeyError, pd.errors.ParserError) as error:
        print("Unable to analyze task data:", error)


if __name__ == "__main__":
    analyze_productivity()

