import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table,
    TableStyle, Image, PageBreak, KeepTogether
)

OUTPUT = "Productivity_Manager_Report.pdf"

NAVY = colors.HexColor("#26364A")
BLUE = colors.HexColor("#365F91")
LIGHT = colors.HexColor("#EEF2F7")
GREY = colors.HexColor("#667085")

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=42,
    leftMargin=42,
    topMargin=42,
    bottomMargin=42
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="ReportTitle",
    parent=styles["Title"],
    fontSize=26,
    leading=32,
    alignment=TA_CENTER,
    textColor=NAVY,
    spaceAfter=12
))

styles.add(ParagraphStyle(
    name="SubtitleCustom",
    parent=styles["Normal"],
    fontSize=11,
    leading=16,
    alignment=TA_CENTER,
    textColor=GREY
))

styles.add(ParagraphStyle(
    name="SectionHeading",
    parent=styles["Heading2"],
    fontSize=15,
    leading=19,
    textColor=NAVY,
    spaceBefore=8,
    spaceAfter=7
))

styles.add(ParagraphStyle(
    name="BodyCustom",
    parent=styles["BodyText"],
    fontSize=9.5,
    leading=14,
    spaceAfter=5
))

styles.add(ParagraphStyle(
    name="BulletCustom",
    parent=styles["BodyText"],
    fontSize=9,
    leading=13,
    leftIndent=12,
    firstLineIndent=-9,
    spaceAfter=3
))

styles.add(ParagraphStyle(
    name="CaptionCustom",
    parent=styles["Normal"],
    fontSize=8,
    leading=10,
    alignment=TA_CENTER,
    textColor=GREY
))

story = []


def heading(text):
    story.append(Paragraph(text, styles["SectionHeading"]))


def paragraph(text):
    story.append(Paragraph(text, styles["BodyCustom"]))


def bullet(text):
    story.append(Paragraph(
        "• " + text,
        styles["BulletCustom"]
    ))


def make_table(data, widths):
    table = Table(data, colWidths=widths, repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#D5DCE5")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, LIGHT]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))

    return table


def footer(canvas, document):
    canvas.saveState()

    width, height = A4

    canvas.setStrokeColor(colors.HexColor("#D5DCE5"))
    canvas.line(42, 29, width - 42, 29)

    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(GREY)

    canvas.drawString(
        42, 17,
        "PRODUCTIVITY MANAGER | PROJECT REPORT"
    )

    canvas.drawRightString(
        width - 42, 17,
        f"Page {document.page}"
    )

    canvas.restoreState()


# ==================================================
# PAGE 1: COVER, OVERVIEW AND OBJECTIVES
# ==================================================

story.append(Spacer(1, 45))

story.append(Paragraph(
    "PRODUCTIVITY MANAGER",
    styles["ReportTitle"]
))

story.append(Paragraph(
    "Python-Based Task Management and Productivity Analysis System",
    styles["SubtitleCustom"]
))

story.append(Spacer(1, 25))

cover_data = [
    ["PROJECT DETAILS", "INFORMATION"],
    ["Project Type", "Python Capstone Project"],
    ["Student", "Pranav Kumar"],
    ["Programme", "B.Tech Artificial Intelligence and Machine Learning"],
    ["University", "K.R. Mangalam University"],
    ["Academic Year", "2026–27"],
    ["Submission Date", "3 December 2026"],
]

story.append(make_table(cover_data, [1.55 * inch, 4.3 * inch]))

story.append(Spacer(1, 18))

heading("1. Project Overview")

paragraph(
    "Productivity Manager is a Python-based application designed to help "
    "users organize tasks, manage deadlines, track completion status and "
    "understand productivity through data analysis and visualizations."
)

heading("2. Project Objectives")

for item in [
    "Create and manage tasks using a menu-driven interface.",
    "Store task records persistently in CSV format.",
    "Validate user input and handle invalid entries.",
    "Analyze productivity using Pandas.",
    "Generate visual reports using Matplotlib.",
    "Test storage functionality using Python unittest."
]:
    bullet(item)


# ==================================================
# PAGE 2: TECHNOLOGIES, FEATURES AND STRUCTURE
# ==================================================

story.append(PageBreak())

heading("3. Technologies Used")

technology_data = [
    ["Technology", "Purpose"],
    ["Python", "Application logic and task management"],
    ["CSV", "Persistent task storage"],
    ["Pandas", "Productivity analysis"],
    ["Matplotlib", "Data visualization"],
    ["Unittest", "Automated testing"],
    ["ReportLab", "PDF report generation"]
]

story.append(make_table(
    technology_data,
    [1.5 * inch, 4.35 * inch]
))

story.append(Spacer(1, 17))

heading("4. Main Features")

for item in [
    "Add, display, update and delete tasks.",
    "Search tasks by title or category.",
    "Assign task categories and priorities.",
    "Set deadlines and track pending or completed tasks.",
    "Calculate completion rate and identify overdue tasks.",
    "Generate category, priority and completion charts."
]:
    bullet(item)

story.append(Spacer(1, 10))

heading("5. Project Structure")

paragraph(
    "The project follows a modular structure to separate different "
    "responsibilities:"
)

structure_data = [
    ["File / Folder", "Responsibility"],
    ["main.py", "Menu-driven application interface"],
    ["task_manager.py", "Task creation and management"],
    ["storage.py", "CSV data storage and retrieval"],
    ["analytics.py", "Productivity analysis and charts"],
    ["data/", "Task data files"],
    ["charts/", "Generated visualizations"],
    ["tests/", "Automated test cases"]
]

story.append(make_table(
    structure_data,
    [1.65 * inch, 4.2 * inch]
))


# ==================================================
# PAGE 3: ANALYSIS, CHARTS AND CONCLUSION
# ==================================================

story.append(PageBreak())

heading("6. Sample Productivity Analysis")

paragraph(
    "The demonstration dataset contains four sample tasks. "
    "The analysis produced the following results:"
)

analysis_data = [
    ["Metric", "Result"],
    ["Total Tasks", "4"],
    ["Completed Tasks", "1"],
    ["Pending Tasks", "3"],
    ["Overdue Tasks", "0"],
    ["Completion Rate", "25.00%"]
]

story.append(make_table(
    analysis_data,
    [3 * inch, 2.85 * inch]
))

story.append(Spacer(1, 12))

heading("7. Productivity Visualizations")

chart_files = [
    ("task_status.png", "Task Completion Status"),
    ("category_analysis.png", "Tasks by Category"),
    ("priority_analysis.png", "Tasks by Priority")
]

chart_cells = []

for filename, caption in chart_files:
    path = os.path.join("charts", filename)

    if os.path.exists(path):
        img = Image(
            path,
            width=2.45 * inch,
            height=1.45 * inch
        )
        img.hAlign = "CENTER"

        cell = [
            img,
            Paragraph(caption, styles["CaptionCustom"])
        ]

        chart_cells.append(cell)

if chart_cells:
    if len(chart_cells) == 1:
        chart_layout = [[chart_cells[0]]]
        chart_widths = [5.85 * inch]

    elif len(chart_cells) == 2:
        chart_layout = [[chart_cells[0], chart_cells[1]]]
        chart_widths = [2.925 * inch, 2.925 * inch]

    else:
        chart_layout = [
            [chart_cells[0], chart_cells[1]],
            [chart_cells[2], ""]
        ]
        chart_widths = [2.925 * inch, 2.925 * inch]

    chart_table = Table(
        chart_layout,
        colWidths=chart_widths
    )

    chart_table.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))

    story.append(chart_table)

story.append(Spacer(1, 8))

heading("8. Testing and Validation")

paragraph(
    "Three automated storage tests passed: storage initialization, "
    "loading an empty task list, and saving and loading task records."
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


# ==================================================
# GENERATE PDF
# ==================================================

doc.build(
    story,
    onFirstPage=footer,
    onLaterPages=footer
)

print("PDF report generated successfully:", OUTPUT)
