import os, sys, csv
from datetime import datetime
sys.stdout.reconfigure(encoding='utf-8')

ROOT = r"F:\DR"
TARGET_FOLDERS = {
    '00_Project_Management', '01_Thesis', '02_Text_and_Witnesses',
    '03_Sources_and_References', '04_Methodology_and_Analysis',
    '05_Chapter_Evidence', '06_Stage_Records', '07_Final_Submission',
    '90_Archive', '98_Unclassified',
    '.venv', '.agents', 'shamela-mcp',
}

all_items = sorted(os.listdir(ROOT))
files = []
dirs = []
for name in all_items:
    full = os.path.join(ROOT, name)
    if os.path.isdir(full):
        dirs.append(name)
    else:
        try:
            size = os.path.getsize(full)
        except Exception:
            size = -1
        files.append((name, size))

print(f"TOTAL ITEMS IN ROOT: {len(all_items)}")
print(f"DIRS: {len(dirs)}")
print(f"FILES: {len(files)}")
print()

print("=== DIRS (root) ===")
for name in dirs:
    tag = "TARGET" if name in TARGET_FOLDERS else "OTHER"
    print(f"  [{tag}] {repr(name)}")
print()

# Classify files by extension
from collections import Counter
ext_count = Counter()
for name, size in files:
    ext = os.path.splitext(name)[1].lower() or '(none)'
    ext_count[ext] += 1

print("=== FILES BY EXTENSION ===")
for ext, cnt in sorted(ext_count.items(), key=lambda x: -x[1]):
    print(f"  {ext}: {cnt}")

print()
print("=== ALL FILES (name | size | extension) ===")
for name, size in files:
    ext = os.path.splitext(name)[1].lower() or ''
    print(f"  {repr(name)} | {size} | {ext}")

# Save CSV for later use
OUT = r"F:\DR\00_Project_Management\_task10a_root_inventory.csv"
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f)
    w.writerow(['name', 'size_bytes', 'extension'])
    for name, size in files:
        ext = os.path.splitext(name)[1].lower() or ''
        w.writerow([name, size, ext])

print()
print(f"CSV saved to: {OUT}")
print(f"CSV file size: {os.path.getsize(OUT)} bytes")