import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

# --- Sheet 1: Status Tracker ---
ws = wb.active
ws.title = "Status Tracker"

headers = ["Req ID", "Request Title", "Submitted By", "Category", "Priority", "Status", "Assigned To", "Submitted Date", "Due Date", "Last Updated", "Notes"]
ws.append(headers)

data = [
    ["REQ-001", "Workflow automation for HR onboarding", "HR Dept", "HR", "High", "In Progress", "Team A", "2026-01-05", "2026-01-20", "2026-01-15", "Classification done, routing in progress"],
    ["REQ-002", "Finance invoice processing automation", "Finance Dept", "Finance", "High", "Completed", "Team B", "2026-01-08", "2026-01-25", "2026-01-22", "UAT passed, deployed"],
    ["REQ-003", "IT helpdesk ticket routing", "IT Support", "IT", "Medium", "In Progress", "Team C", "2026-01-10", "2026-02-05", "2026-01-18", "Testing integration"],
    ["REQ-004", "Sales lead qualification workflow", "Sales Dept", "Sales", "Medium", "Not Started", "Team A", "2026-01-12", "2026-02-10", "2026-01-12", "Awaiting stakeholder input"],
    ["REQ-005", "Customer support ticket auto-reply", "Support Team", "Support", "Low", "Completed", "Team B", "2026-01-15", "2026-01-30", "2026-01-28", "Deployed and monitored"],
    ["REQ-006", "Procurement approval workflow", "Procurement", "Procurement", "High", "In Progress", "Team C", "2026-01-18", "2026-02-15", "2026-01-20", "Process mapping done"],
    ["REQ-007", "Marketing campaign automation", "Marketing", "Marketing", "Low", "On Hold", "Team A", "2026-01-20", "2026-02-20", "2026-01-25", "Waiting for budget approval"],
    ["REQ-008", "Compliance reporting automation", "Legal", "Compliance", "High", "Not Started", "Team B", "2026-01-22", "2026-02-25", "2026-01-22", "Requirements gathering"],
]
for row in data:
    ws.append(row)

# Styling
header_fill = PatternFill(start_color="0D1B2A", end_color="0D1B2A", fill_type="solid")
header_font = Font(bold=True, color="00BCD4", size=11)
thin = Side(style="thin", color="444444")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
for cell in ws[1]:
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = border

for row in ws.iter_rows(min_row=2):
    for cell in row:
        cell.border = border
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    # Status color coding
    status_cell = row[5]
    status_colors = {"Completed": "2E7D32", "In Progress": "1565C0", "Not Started": "757575", "On Hold": "F57C00"}
    if status_cell.value in status_colors:
        status_cell.fill = PatternFill(start_color=status_colors[status_cell.value], end_color=status_colors[status_cell.value], fill_type="solid")
        status_cell.font = Font(color="FFFFFF", bold=True)

widths = [9, 32, 14, 12, 10, 14, 9, 14, 12, 14, 35]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.row_dimensions[1].height = 30
ws.freeze_panes = "A2"

# --- Sheet 2: Stakeholder Tracker ---
ws2 = wb.create_sheet("Stakeholder Tracker")
ws2.append(["Stakeholder", "Role", "Department", "Contact", "Input Provided", "Status", "Last Contact"])
stakeholders = [
    ["John Smith", "Project Manager", "PMO", "john@company.com", "Scope & timeline", "Active", "2026-01-20"],
    ["Sarah Lee", "Business Analyst", "Business Ops", "sarah@company.com", "Requirements", "Active", "2026-01-18"],
    ["Mike Chen", "Process Owner", "Operations", "mike@company.com", "Process details", "Active", "2026-01-15"],
    ["Priya Sharma", "QA Lead", "Quality", "priya@company.com", "UAT criteria", "Active", "2026-01-22"],
    ["David Kim", "IT Support", "IT", "david@company.com", "Integration reqs", "Active", "2026-01-19"],
]
for s in stakeholders:
    ws2.append(s)
for cell in ws2[1]:
    cell.fill = header_fill; cell.font = header_font; cell.border = border; cell.alignment = Alignment(horizontal="center")
for row in ws2.iter_rows(min_row=2):
    for cell in row:
        cell.border = border; cell.alignment = Alignment(vertical="center", wrap_text=True)
for i, w in enumerate([16, 16, 14, 22, 24, 10, 14], 1):
    ws2.column_dimensions[get_column_letter(i)].width = w

# --- Sheet 3: Issue Log ---
ws3 = wb.create_sheet("Issue Log")
ws3.append(["Issue ID", "Date Raised", "Description", "Raised By", "Priority", "Status", "Owner", "Resolution", "Closed Date"])
issues = [
    ["ISS-001", "2026-01-10", "Integration delay with HR system", "Sarah Lee", "High", "Open", "David Kim", "Pending vendor response", ""],
    ["ISS-002", "2026-01-12", "UAT test data missing", "Priya Sharma", "Medium", "Resolved", "Mike Chen", "Test data provided", "2026-01-15"],
    ["ISS-003", "2026-01-15", "Classification accuracy below target", "John Smith", "High", "In Progress", "Team C", "Retraining model", ""],
    ["ISS-004", "2026-01-18", "Stakeholder unavailability for review", "Sarah Lee", "Low", "Open", "John Smith", "Rescheduled meeting", ""],
]
for i in issues:
    ws3.append(i)
for cell in ws3[1]:
    cell.fill = header_fill; cell.font = header_font; cell.border = border; cell.alignment = Alignment(horizontal="center")
for row in ws3.iter_rows(min_row=2):
    for cell in row:
        cell.border = border; cell.alignment = Alignment(vertical="center", wrap_text=True)
for i, w in enumerate([9, 12, 35, 14, 10, 12, 12, 28, 12], 1):
    ws3.column_dimensions[get_column_letter(i)].width = w

# --- Sheet 4: Metrics Dashboard ---
ws4 = wb.create_sheet("Metrics Dashboard")
ws4.append(["Metric", "Target", "Actual", "Status", "Trend"])
metrics = [
    ["Avg Processing Time (days)", "< 2", "1.8", "On Track", "↓ Improving"],
    ["Classification Accuracy", "> 95%", "93%", "At Risk", "↑ Improving"],
    ["SLA Compliance", "> 90%", "91%", "On Track", "→ Stable"],
    ["Stakeholder Satisfaction", "> 4.5/5", "4.6", "On Track", "↑ Improving"],
    ["UAT Pass Rate", "100%", "96%", "At Risk", "↑ Improving"],
    ["Requests Completed", "8", "2", "In Progress", "↑ Improving"],
]
for m in metrics:
    ws4.append(m)
for cell in ws4[1]:
    cell.fill = header_fill; cell.font = header_font; cell.border = border; cell.alignment = Alignment(horizontal="center")
for row in ws4.iter_rows(min_row=2):
    for cell in row:
        cell.border = border; cell.alignment = Alignment(vertical="center", wrap_text=True)
for i, w in enumerate([30, 12, 10, 12, 16], 1):
    ws4.column_dimensions[get_column_letter(i)].width = w

out = r"C:\WINDOWS\system32\DigitalWorkflowAutomation_Project\trackers\Status_Tracker.xlsx"
wb.save(out)
print("Saved:", out)
