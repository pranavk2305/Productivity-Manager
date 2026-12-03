# Productivity Manager

A Python-based task management and productivity analysis system developed as a semester capstone project.

## Project Overview

Productivity Manager is a command-line application that helps users organise daily tasks, track completion status, manage deadlines, and analyse productivity through data summaries, charts, and a generated PDF report.

## Features

- Add, display, update, and delete tasks
- Search tasks by title or category
- Assign categories and priorities
- Set task deadlines
- Store task records in CSV format
- Calculate task completion percentage
- Identify overdue tasks
- Generate productivity charts
- Generate a formatted PDF project report
- Validate user input
- Run automated unit tests

## Technologies Used

- Python
- Pandas
- Matplotlib
- ReportLab
- CSV File Handling
- Unittest

## Project Structure

```text
Productivity-Manager/
├── main.py
├── task_manager.py
├── storage.py
├── analytics.py
├── generate_report.py
├── generate_report_backup.py
├── Productivity_Manager_Report.pdf
├── data/
│   └── tasks.csv
├── charts/
│   ├── task_status.png
│   ├── category_analysis.png
│   └── priority_analysis.png
├── tests/
│   └── test_storage.py
├── screenshots/
│   ├── 01_main_menu.png
│   ├── 02_task_management.png
│   ├── 03_productivity_analysis.png
│   ├── 04_productivity_charts.png
│   ├── 05_test_results.png
│   └── 06_final_report.png
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/pranavk2305/Productivity-Manager.git
```

2. Enter the project directory:

```bash
cd Productivity-Manager
```

3. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python main.py
```

## Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

Three automated storage tests are included.

## Productivity Analysis

Select option 7 in the application menu to generate:

- Total, completed, and pending task counts
- Overdue task count
- Completion percentage
- Category-wise task summary
- Priority-wise task summary
- Three productivity charts

Charts are saved in the `charts/` directory.

## Generate PDF Report

Run the following command to generate the formatted project report:

```bash
python generate_report.py
```

The generated report is saved as:

`Productivity_Manager_Report.pdf`

The report includes project information, objectives, technologies, features, productivity analysis, charts, testing results, and project outcomes.

## Testing Results

Three automated storage tests passed:

- Storage initialization
- Loading an empty task list
- Saving and loading task records

Six manual validation checks passed:

- Invalid menu choice
- Empty task title
- Invalid category
- Invalid priority
- Invalid date format
- Non-existent task ID

## Sample Analysis

The demonstration dataset contains four tasks:

| Metric | Result |
|---|---:|
| Total Tasks | 4 |
| Completed Tasks | 1 |
| Pending Tasks | 3 |
| Overdue Tasks | 0 |
| Completion Rate | 25% |

## Screenshots

The `screenshots/` directory contains six screenshots demonstrating:

1. Application main menu
2. Task management
3. Productivity analysis
4. Productivity charts
5. Automated test results
6. Generated PDF report

## Project Outcome

This project demonstrates Python programming, modular development, file handling, data analysis, data visualization, input validation, automated testing, and PDF report generation.

It provides practical experience in developing a complete beginner-level Python application.
