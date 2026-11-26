import sys

sys.stdout.reconfigure(encoding='utf-8')

g3_path = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتورahs\MASTER_RESEARCH_PROJECT\05_G3_METHODOLOGY_DESIGN\01_G3_001_EXECUTION\G3_001_01_REFERENCE_FILE_SHA256_VERIFICATION.txt"

with open(g3_path, 'r', encoding='utf-8', errors='ignore') as f:
    print(f.read())
