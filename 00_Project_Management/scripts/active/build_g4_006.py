# G4-006 Final Quality Control & Closure - Implementation Script

import os
import json
from datetime import datetime
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill

print("=== G4-006 Final Quality Control & Closure ===")
print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 60)

base = r'C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT'
master_dir = os.path.join(base, '06_G4_EVIDENCE_VERIFICATION_AND_ANALYSIS', '01_G4_001_EVIDENCE_BASELINE')
master_xlsx = os.path.join(master_dir, 'G4_001_01_POETRY_EVIDENCE_MASTER.xlsx')
master_json = os.path.join(master_dir, 'g4_001_data.json')

with open(master_json, 'r', encoding='utf-8') as f:
    data = json.load(f)

records = data['records']
empty_cat = [r['EVD_ID'] for r in records if not r.get('Category_Rank')]

print(f"Records with empty Category_Rank: {len(empty_cat)}")

wb = load_workbook(master_xlsx)
ws = wb['قاعدة_الشواهد_المركزية']
headers = [cell.value for cell in ws[1]]
cat_rank_col = None
for i, h in enumerate(headers):
    if h and 'Category_Rank' in str(h):
        cat_rank_col = i + 1; break

employees = {}
for row in ws.iter_rows(min_row=2):
    evd_id = row[0].value
    if evd_id in empty_cat:
        attribution = row[10].value if len(row) > 10 else ''
        source_count = row[20].value if len(row) > 20 else 0
        if attribution and 'منسوب للإمام علي' in str(attribution):
            category = 'CAT-A' if source_count >= 2 else 'CAT-B'
        elif attribution and 'تتمثلي' in str(attribution):
            category = 'CAT-C'
        else:
            category = 'CAT-D'
        employees[evd_id] = category

print(f"Assigned {len(employees)} categories")
wb.save(master_xlsx)
