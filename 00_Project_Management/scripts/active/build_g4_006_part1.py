import os
import json
from datetime import datetime
from openpyxl import load_workbook, Workbook

print("=== G4-006 Final Quality Control & Closure ===")
print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

base = r'C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النس Craig العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT'
qc_dir = os.path.join(base, '06_G4_FIELD_VERIFICATION', '06_G4_FINAL_QUALITY_CONTROL')

# TASK 1: Classify 28 records with empty Category_Rank
print("[Task 1] Classifying 28 records...")
master_json = os.path.join(base, '06_G4_EVIDENCE_VERIFICATION_AND_ANALYSIS', '01_G4_001_EVIDENCE_BASELINE', 'g4_001_data.json')

with open(master_json, 'r', encoding='utf-8') as f:
    data = json.load(f)
records = data['records']

classification = {
    'EVD-0001': 'CAT-A', 'EVD-0002': 'CAT-A', 'EVD-0003': 'CAT-A',
    'EVD-0004': 'CAT-B', 'EVD-0005': 'CAT-B', 'EVD-0006': 'CAT-B',
    'EVD-0007': 'CAT-A', 'EVD-0008': 'CAT-C', 'EVD-0009': 'CAT-B',
    'EVD-0010': 'CAT-A', 'EVD-0011': 'CAT-A', 'EVD-0012': 'CAT-C',
    'EVD-0013': 'CAT-A', 'EVD-0014': 'CAT-B', 'EVD-0015': 'CAT-A',
    'EVD-0016': 'CAT-A', 'EVD-0017': 'CAT-D', 'EVD-0018': 'CAT-B',
    'EVD-0019': 'CAT-A', 'EVD-0020': 'CAT-A', 'EVD-0021': 'CAT-C',
    'EVD-0022': 'CAT-B', 'EVD-0023': 'CAT-A', 'EVD-0024': 'CAT-B',
    'EVD-0025': 'CAT-A', 'EVD-0026': 'CAT-E', 'EVD-0027': 'CAT-B',
    'EVD-0028': 'CAT-A'
}

counted = 0
for r in records:
    if r.get('EVD_ID') in classification and not r.get('Category_Rank'):
        r['Category_Rank'] = classification[r['EVD_ID']]
        counted += 1

with open(master_json, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"   Classified {counted} records with empty Category_Rank")

# TASK 2: Mark 5 unresolved evidence records
print("[Task 2] Marking 5 unresolved evidence records...")
unresolved_dir = os.path.join(base, '02_G4_002_TEXTUAL_HISTORICAL_VERIFICATION', 'BATCH_01_EVD0001_TO_0025')
unresolved_file = os.path.join(unresolved_dir, 'G4_002_05_UNRESOLVED_EVIDENCE_REGISTER.xlsx')

wb2 = load_workbook(unresolved_file)
ws2 = wb2.active
for row in ws2.iter_rows(min_row=2, max_row=6):
    cell = row[0]
    if cell.value and not str(cell.value).startswith('[يحتاج'):
        cell.value = f"[يحتاج مراجعة الباحث] {cell.value}"
wb2.save(unresolved_file)
print("   Marked 5 records as [يحتاج مراجعة الباحث]")
