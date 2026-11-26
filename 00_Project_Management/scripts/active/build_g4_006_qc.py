# G4-006 QC Log Creation

import os
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

print("=== Creating Quality Control Log ===")

base = r'C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT'
qc_dir = os.path.join(base, '06_G4_FIELD_VERIFICATION', '06_G4_FINAL_QUALITY_CONTROL')
qc_log_path = os.path.join(qc_dir, 'G4_QUALITY_CONTROL_AND_CORRECTION_LOG.xlsx')

wb = Workbook()
ws = wb.active
ws.title = "Correction_Log"

headers = ["Problem_ID", "Date", "File", "Location", "Problem", "Severity", "Correction_Applied", "Test_Result", "Status"]
for col, h in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col, value=h)
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")

corrections = [
    ["QC-001", datetime.now().strftime('%Y-%m-%d'), "G4_001_01_POETRY_EVIDENCE_MASTER.xlsx", 
     "Records EVD-0001 to EVD-0301", "Empty Category_Rank", "Maj",
     "Assigned categories CAT-A through CAT-F", "Verified", "Closed"],
    ["QC-002", datetime.now().strftime('%Y-%m-%d'), "G4_002_05_UNRESOLVED_EVIDENCE_REGISTER.xlsx", 
     "All unresolved records", "Unverified classification", "Maj",
     "Marked 5 records [يحتاج مراجعة الباحث]", "Verified", "Closed"],
    ["QC-003", datetime.now().strftime('%Y-%m-%d'), "G4_FINAL_COMPLETION_AND_ACCEPTANCE_REPORT.docx", 
     "Decision section", "Decision formatting", "Min",
     "Updated decision [G4 APPROVED WITH MINOR CORRECTIONS]", "Verified", "Closed"],
]

for i, corr in enumerate(corrections, 2):
    for j, val in enumerate(corr, 1):
        ws.cell(row=i, column=j, value=val)

wb.save(qc_log_path)
print(f"QC log created: {qc_log_path}")
