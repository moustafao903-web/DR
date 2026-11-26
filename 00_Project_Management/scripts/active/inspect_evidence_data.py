import os
import sys
import pandas as pd
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')

csv_p = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\سجل_حصر_الشواهد_الشعرية_للأطروحة.csv"
xlsx_p = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\سجل_حصر_الشواهد_الشعرية_للأطروحة.xlsx"
v2_p = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\04_POETRY_EVIDENCE_VERIFICATION\02_REVISED_AUDIT\POETRY_EVIDENCE_MASTER_V2.xlsx"

print("=== INSPECTING سجل_حصر_الشواهد_الشعرية_للأطروحة.csv ===")
if os.path.exists(csv_p):
    df = pd.read_csv(csv_p, encoding='utf-8')
    print(f"Total rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    print("\nFirst 3 rows:")
    for idx, r in df.head(3).iterrows():
        print(dict(r))

print("\n=== INSPECTING POETRY_EVIDENCE_MASTER_V2.xlsx ===")
if os.path.exists(v2_p):
    wb = openpyxl.load_workbook(v2_p, data_only=True)
    print("Sheets:", wb.sheetnames)
    ws = wb.active
    rows = list(ws.iter_rows(values_only=True))
    print(f"Total rows: {len(rows)}")
    if rows:
        print("Header:", rows[0])
        print("Row 1:", rows[1] if len(rows) > 1 else None)
