import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

root_dir = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه"

print("=== SEARCHING FOR G2 AND G3 FILES / FOLDERS ===")
found = []
for root, dirs, files in os.walk(root_dir):
    for d in dirs:
        if any(k in d.upper() for k in ["G2", "G3", "METHODOLOGY", "COMPARATIVE"]):
            found.append(("DIR", os.path.join(root, d)))
    for f in files:
        if any(k in f.upper() for k in ["G2", "G3", "METHODOLOGY", "COMPARATIVE"]):
            found.append(("FILE", os.path.join(root, f)))

for kind, p in found:
    rel = os.path.relpath(p, root_dir)
    print(f"[{kind}] {rel} ({os.path.getsize(p) if kind=='FILE' else ''} bytes)")
