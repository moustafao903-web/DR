import os, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(r"F:\DR")

print("=== ROOT ===")
print(f"Exists: {ROOT.exists()}, Is dir: {ROOT.is_dir()}")
print()

items = sorted(ROOT.iterdir(), key=lambda p: p.name)
folders = [p for p in items if p.is_dir()]
files = [p for p in items if p.is_file()]

print(f"FOLDERS: {len(folders)}")
for p in folders:
    print(f"  [DIR] {repr(p.name)}")

print(f"\nFILES: {len(files)}")
for p in files:
    try:
        size = p.stat().st_size
        print(f"  [FILE] {repr(p.name)} | {size} bytes")
    except Exception as e:
        print(f"  [FILE] {repr(p.name)} | ERROR: {e}")

print("\n=== TARGET FOLDER CONTENTS ===")
targets = [
    "05_DOCX_THESIS",
    "MASTER_RESEARCH_PROJECT",
    "09_EXECUTION_ARCHIVE",
    "النسخة العاملة المعتمدة - مرحلة الإقفال",
]
for t in targets:
    p = ROOT / t
    print(f"\n--- {repr(t)} ---")
    print(f"exists={p.exists()}")
    if p.exists() and p.is_dir():
        try:
            sub = sorted(p.iterdir(), key=lambda x: x.name)
            print(f"children: {len(sub)}")
            for s in sub:
                tag = "[DIR]" if s.is_dir() else "[FILE]"
                try:
                    sz = s.stat().st_size if s.is_file() else 0
                    print(f"  {tag} {repr(s.name)} | {sz} bytes")
                except Exception as e:
                    print(f"  {tag} {repr(s.name)} | ERROR: {e}")
        except Exception as e:
            print(f"ERROR reading: {e}")