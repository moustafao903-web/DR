import os
import sys
import hashlib

sys.stdout.reconfigure(encoding='utf-8')

root_base = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه"

print(f"Scanning from: {root_base}")

def get_tree(start_path, max_depth=4):
    for root, dirs, files in os.walk(start_path):
        rel_path = os.path.relpath(root, start_path)
        depth = rel_path.count(os.sep) if rel_path != "." else 0
        if depth > max_depth:
            continue
        indent = "  " * depth
        print(f"{indent}[DIR] {os.path.basename(root)} (rel: {rel_path})")
        for f in files:
            # show file info
            fp = os.path.join(root, f)
            try:
                sz = os.path.getsize(fp)
                print(f"{indent}  [FILE] {f} ({sz} bytes)")
            except Exception as e:
                print(f"{indent}  [FILE] {f} (error: {e})")

print("\n--- Subdirectories in base ---")
for item in os.listdir(root_base):
    full = os.path.join(root_base, item)
    if os.path.isdir(full):
        print(f"Directory in root: {item}")
        get_tree(full, max_depth=3)
    else:
        try:
            print(f"File in root: {item} ({os.path.getsize(full)} bytes)")
        except:
            print(f"File in root: {item}")
