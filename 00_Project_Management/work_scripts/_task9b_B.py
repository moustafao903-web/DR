import os, sys
sys.stdout.reconfigure(encoding='utf-8')
ROOT = r"F:\DR\03_SCRIPTS_TOOLS"

if not os.path.exists(ROOT):
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

items = sorted(os.listdir(ROOT))
files = []
dirs = []
for name in items:
    full = os.path.join(ROOT, name)
    if os.path.isdir(full):
        dirs.append(name)
    else:
        try:
            size = os.path.getsize(full)
        except Exception:
            size = -1
        files.append((name, size))

print(f"TOTAL ITEMS: {len(items)}")
print(f"FILES: {len(files)}")
print(f"DIRS: {len(dirs)}")
print()
print("=== FILES ===")
for name, size in files:
    print(f"{repr(name)} | {size}")
print()
print("=== DIRS ===")
for name in dirs:
    print(repr(name))