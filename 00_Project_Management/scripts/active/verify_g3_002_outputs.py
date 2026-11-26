import os
import sys
import hashlib
import docx
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')

target_dir = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT\05_G3_METHODOLOGY_DESIGN\02_G3_002_FINAL_METHODOLOGY"

def get_sha256(fp):
    h = hashlib.sha256()
    with open(fp, 'rb') as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest().upper()

print("=" * 80)
print(f"VERIFICATION OF G3-002 DELIVERABLES IN:\n{target_dir}")
print("=" * 80)

for f in sorted(os.listdir(target_dir)):
    fp = os.path.join(target_dir, f)
    if os.path.isdir(fp):
        continue
    sz = os.path.getsize(fp)
    sha = get_sha256(fp)
    print(f"\nFILE: {f}")
    print(f"  Path: {fp}")
    print(f"  Size: {sz} bytes")
    print(f"  SHA-256: {sha}")

    if f.endswith('.docx'):
        try:
            d = docx.Document(fp)
            words = sum(len(p.text.split()) for p in d.paragraphs)
            print(f"  [DOCX CHECK] Valid! Paras: {len(d.paragraphs)}, Tables: {len(d.tables)}, Words: ~{words}")
        except Exception as e:
            print(f"  [DOCX CHECK] FAILED: {e}")
    elif f.endswith('.xlsx'):
        try:
            wb = openpyxl.load_workbook(fp, data_only=True)
            print(f"  [XLSX CHECK] Valid! Sheets ({len(wb.sheetnames)}): {wb.sheetnames}")
            for s in wb.sheetnames:
                ws = wb[s]
                print(f"    - Sheet '{s}': {ws.max_row} rows, {ws.max_column} cols")
        except Exception as e:
            print(f"  [XLSX CHECK] FAILED: {e}")
    elif f.endswith('.md'):
        with open(fp, 'r', encoding='utf-8') as mf:
            lines = mf.readlines()
            print(f"  [MD CHECK] Valid! Lines: {len(lines)}")
