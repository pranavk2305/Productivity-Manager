
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, Image, PageBreak
)

OUTPUT = "Productivity_Manager_Report.pdf"

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=45,
    bottomMargin=45
)

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="Caption",
    parent=styles["Normal"],
    alignment=TA_CENTER,
    fontSize=9,
    textColor=colors.grey,
    spaceAfter=8
))
styles.add(ParagraphStyle(
    name="ReportTitle",
    parent=styles["Title"],
    alignment=TA_CENTER,
    fontSize=24,
    leading=30,
    spaceAfter=18
))

story = []

def heading(text):
    story.append(Paragraph(text, styles["Heading2"]))
    story.append(Spacer(1, 8))

def paragraph(text):
    story.append(Paragraph(text, styles["BodyText"]))
    story.append(Spacer(1, 9))


# Cover
story.append(Spacer(1, 75))
story.append(Paragraph("PRODUCTIVITY MANAGER", styles["ReportTitle"]))
story.append(Paragraph(
    "Python-Based Task Management and Productivity Analysis System",
    ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=12
    )
))
story.append(Spacer(1, 45))

paragraph("<b>Project Type:</b> Python Capstone Project")
paragraph("<b>Student:</b> Pranav Kumar")
paragraph("<b>Programme:</b> B.Tech Artificial Intelligence and Machine Learning")
paragraph("<b>University:</b> K.R. Mangalam University")
paragraph("<b>Academic Year:</b> 2026-27")
paragraph("<b>Submission Date:</b> 3 December 2026")

story.append(PageBreak())

# Overview
heading("1. Project Overview")
paragraph(
    "Productivity Manager is a Python-based application designed to help "
    "users organize tasks, manage deadlines, track completion status and "
    "understand productivity through data analysis and visualizations."
)

heading("2. Objectives")
for item in [
    "Create and manage tasks using a menu-driven interface.",
    "Store task records persistently in CSV format.",
    "Validate user input and handle invalid entries.",
    "Analyze productivity using Pandas.",
    "Generate visual reports using Matplotlib.",
    "Test storage functionality using Python unittest."
]:
    paragraph("• " + item)

heading("3. Technologies Used")
data = [
    ["Technology", "Purpose"],
    ["Python", "Application logic and task management"],
    ["CSV", "Persistent task storage"],
    ["Pandas", "Productivity analysis"],
    ["Matplotlib", "Data visualization"],
    ["Unittest", "Automated testing"],
    ["ReportLab", "PDF report generation"]
]

table = Table(data, colWidths=[1.5 * inch, 4.5 * inch])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#26364A")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 8),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
]))
story.append(table)
story.append(Spacer(1, 15))

heading("4. Main Features")
for item in [
    "Add, display, update and delete tasks.",
    "Search tasks by title or category.",
    "Assign task categories and priorities.",
    "Set deadlines and track pending or completed tasks.",
    "Calculate completion rate and identify overdue tasks.",
    "Generate category, priority and completion charts."
]:
    paragraph("• " + item)

heading("5. Project Structure")
paragraph(
    "The project is organized into separate modules: main.py handles the "
    "menu, task_manager.py manages tasks, storage.py handles CSV storage, "
    "and analytics.py performs analysis and creates charts. The data, "
    "charts and tests are stored in their respective folders."
)

story.append(PageBreak())

# Analysis
heading("6. Sample Productivity Analysis")
paragraph(
    "The demonstration dataset contains four sample tasks. The analysis "
    "produced the following results:"
)

data = [
    ["Metric", "Result"],
    ["Total Tasks", "4"],
    ["Completed Tasks", "1"],
    ["Pending Tasks", "3"],
    ["Overdue Tasks", "0"],
    ["Completion Rate", "25.00%"]
]
table = Table(data, colWidths=[3 * inch, 3 * inch])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#26364A")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("PADDING", (0, 0), (-1, -1), 8)
]))
story.append(table)
story.append(Spacer(1, 18))

heading("7. Productivity Visualizations")

for filename, caption in [
    ("task_status.png", "Figure 1: Task Completion Status"),
    ("category_analysis.png", "Figure 2: Tasks by Category"),
    ("priority_analysis.png", "Figure 3: Tasks by Priority")
]:
    path = os.path.join("charts", filename)
    if os.path.exists(path):
        img = Image(path, width=4.5 * inch, height=2.7 * inch)
        img.hAlign = "CENTER"
        story.append(img)
        story.append(Paragraph(caption, styles["Caption"]))
        story.append(Spacer(1, 12))

# Testing
heading("8. Testing and Validation")
paragraph(
    "Three automated storage tests passed: storage initialization, loading "
    "an empty task list, and saving and loading task records."
)
paragraph(
    "Six manual validation checks passed: invalid menu choice, empty task "
    "title, invalid category, invalid priority, invalid date format and "
    "non-existent task ID."
)

heading("9. Conclusion")
paragraph(
    "The Productivity Manager successfully demonstrates modular Python "
    "programming, file handling, data analysis, visualization, input "
    "validation and automated testing. It provides a working foundation "
    "for managing tasks and understanding productivity."
)

doc.build(story)

print("PDF report generated:", OUTPUT)
