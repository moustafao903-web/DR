import openpyxl
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

g1_path = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT\03_G1_DIAGNOSIS\03_G1_002_RECONCILIATION\G1_002R_01_REFERENCE_VERSION_VERIFICATION.xlsx"
g3_path = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتورahs\MASTER_RESEARCH_PROJECT\05_G3_METHODOLOGY_DESIGN\01_G3_001_EXECUTION\G3_001_01_REFERENCE_FILE_SHA256_VERIFICATION.txt"

print("=== READING G1_002R_01 ===")
if os.path.exists(g1_path):
    wb = openpyxl.load_workbook(g1_path)
    for sheet in wb.sheetnames:
        print(f"Sheet: {sheet}")
        ws = wb[sheet]
        for row in ws.iter_rows(values_only=True):
            if any(row):
                print("  ", [str(c)[:50] if c is not None else "" for c in row])
else:
    print(f"File not found: {g1_path}")

print("\n=== READING G3_001_01 ===")
if os.path.exists(g3_path):
    with open(g3_path, 'r', encoding='utf-8', errors='ignore') as f:
        print(f.read())
else:
    print(f"File not found: {g3_path}")
