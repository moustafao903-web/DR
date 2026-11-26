import openpyxl
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

xlsx_p = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\سجل_حصر_الشواهد_الشعرية_للأطروحة.xlsx"
v2_p = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\04_POETRY_EVIDENCE_VERIFICATION\02_REVISED_AUDIT\POETRY_EVIDENCE_MASTER_V2.xlsx"

print("=== READING سجل_حصر_الشواهد_الشعرية_للأطروحة.xlsx ===")
if os.path.exists(xlsx_p):
    wb = openpyxl.load_workbook(xlsx_p, data_only=True)
    print("Sheets:", wb.sheetnames)
    for sname in wb.sheetnames:
        ws = wb[sname]
        print(f"\nSheet {sname}: {ws.max_row} rows, {ws.max_column} cols")
        for r in list(ws.iter_rows(values_only=True))[:5]:
            print("  ", [str(c)[:35] if c is not None else "" for c in r[:8]])

print("\n=== READING POETRY_EVIDENCE_MASTER_V2.xlsx ===")
if os.path.exists(v2_p):
    wb2 = openpyxl.load_workbook(v2_p, data_only=True)
    print("Sheets:", wb2.sheetnames)
    for sname in wb2.sheetnames:
        ws = wb2[sname]
        print(f"\nSheet {sname}: {ws.max_row} rows, {ws.max_column} cols")
        for r in list(ws.iter_rows(values_only=True))[:5]:
            print("  ", [str(c)[:35] if c is not None else "" for c in r[:8]])
