import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

dir_ahs = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتورahs"
print(f"Checking {dir_ahs}: exists={os.path.exists(dir_ahs)}")

if os.path.exists(dir_ahs):
    for root, dirs, files in os.walk(dir_ahs):
        rel = os.path.relpath(root, dir_ahs)
        indent = "  " * (rel.count(os.sep) if rel != "." else 0)
        print(f"{indent}[DIR] {os.path.basename(root)} (rel: {rel})")
        for f in files:
            fp = os.path.join(root, f)
            print(f"{indent}  [FILE] {f} ({os.path.getsize(fp)} bytes)")
