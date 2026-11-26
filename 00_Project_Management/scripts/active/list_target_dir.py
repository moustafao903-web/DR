import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

base = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال"

print(f"Listing full tree under: {base}")
for root, dirs, files in os.walk(base):
    rel = os.path.relpath(root, base)
    indent = "  " * (rel.count(os.sep) if rel != "." else 0)
    print(f"{indent}[DIR] {os.path.basename(root)} (rel: {rel})")
    for f in files:
        fp = os.path.join(root, f)
        try:
            sz = os.path.getsize(fp)
            print(f"{indent}  [FILE] {f} ({sz} bytes)")
        except Exception as e:
            print(f"{indent}  [FILE] {f} ({e})")
