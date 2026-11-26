import os
import sys

paths = [
    r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT",
    r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\MASTER_RESEARCH_PROJECT",
    r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\MASTER_RESEARCH_PROJECT",
    r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه"
]

print("=== PATH EXISTENCE CHECK ===")
for p in paths:
    exists = os.path.exists(p)
    print(f"Path: {p}")
    print(f"Exists: {exists}")
    if exists:
        try:
            subdirs = [d for d in os.listdir(p) if os.path.isdir(os.path.join(p, d))]
            files = [f for f in os.listdir(p) if os.path.isfile(os.path.join(p, f))]
            print(f"  Subdirs ({len(subdirs)}): {subdirs}")
            print(f"  Files ({len(files)}): {files[:15]}")
        except Exception as e:
            print(f"  Error reading dir: {e}")
    print("-" * 50)
