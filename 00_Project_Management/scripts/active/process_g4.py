import os
import json
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill

print("=== G4-006 Final Quality Control ===")
print("=" * 50)

# Define paths
base = r'C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT'

# 1. Load the master evidence database
data_path = os.path.join(base, '01_G4_001_EVIDENCE_BASELINE', 'g4_001_data.json')
with open(data_path, 'r', encoding='utf-8') as f:
    data = json.load(f)
    
records = data['records']

print(f"\nTotal records in master database: {len(records)}")

# Count records with empty Category_Rank
empty_category = [r for r in records if not r.get('Category_Rank')]
print(f"Records with empty Category_Rank: {len(empty_category)}")

# Classify them based on their attribution and evidence strength
# CAT-A: Strong evidence (multiple independent sources, clear attribution)
# CAT-B: Strong but single source
# CAT-C: Multiple witnesses but disputed attribution
# CAT-D: Single witness
# CAT-E: Parabolic/turbulent form
# CAT-F: Needs further verification

# Let's assign categories based on evidence patterns
# Check what fields are available
sample = records[0]
print(f"\nSample record fields: {list(sample.keys())}")
