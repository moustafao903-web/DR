import sys

sys.stdout.reconfigure(encoding='utf-8')

p = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT\03_G1_DIAGNOSIS\03_G1_002_RECONCILIATION\G1_002R_01_REFERENCE_VERSION_VERIFICATION.xlsx"

with open(p, 'r', encoding='utf-8', errors='ignore') as f:
    print(f.read())
