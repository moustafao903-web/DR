import os
import json
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

print("=== G4-006 Final Quality Control ===")
print("=" * 50)

base = r'C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT'
qc_dir = os.path.join(base, '06_G4_FIELD_VERIFICATION', '06_G4_FINAL_QUALITY_CONTROL')

# Load master data
data_path = os.path.join(base, '01_G4_001_EVIDENCE_BASELINE', 'g4_001_data.json')
with open(data_path, 'r', encoding='utf-8') as f:
    data = json.load(f)
    
records = data['records']

print(f"\n1. Master database loaded: {len(records)} records")

# Count records needing Category_Rank classification
empty_cat = [r for r in records if not r.get('Category_Rank')]
print(f"2. Records with empty Category_Rank: {len(empty_cat)}")

# Assign categories based on evidence patterns
# CAT-A: Reliable and stable (multiple independent sources)
# CAT-B: Well-known with multiple witnesses
# CAT-C: From diwan with disputes
# CAT-D: Multi-verse (mixed prose/poetry)
# CAT-E: Poor, need comparison
# CAT-F: Needs further verification

# Let's check some sample records to understand the data structure
for i, rec in enumerate(records[:5]):
    print(f"\nSample {i}: EVD-{rec.get('EVD_ID', 'N/A')}")
    print(f"  Attribution: {rec.get('Attribution_Initial', 'N/A')}")
    print(f"  Category: {rec.get('Category_Rank', 'N/A')}")
    print(f"  Meter: {rec.get('Poetic_Meter', 'N/A')}")
    print(f"  Chapter: {rec.get('Chapter_Num', 'N/A')}")
