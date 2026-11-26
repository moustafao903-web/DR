import os, sys
sys.stdout.reconfigure(encoding='utf-8')

SRC = r"F:\DR\03_SCRIPTS_TOOLS"
DST = r"F:\DR\00_Project_Management\scripts\active"
SHELL_ARCHIVE = r"F:\DR\90_Archive\03_SCRIPTS_TOOLS_SHELL"

if not os.path.exists(SRC):
    print(f"ERROR: {SRC} not found")
    sys.exit(1)

os.makedirs(DST, exist_ok=True)

items = sorted(os.listdir(SRC))
print(f"BEFORE: items in src = {len(items)}")

moved = 0
failed = 0
for name in items:
    src_path = os.path.join(SRC, name)
    dst_path = os.path.join(DST, name)
    if os.path.exists(dst_path):
        base, ext = os.path.splitext(name)
        n = 1
        while os.path.exists(os.path.join(DST, f"{base}_dup{n}{ext}")):
            n += 1
        dst_path = os.path.join(DST, f"{base}_dup{n}{ext}")
    try:
        os.rename(src_path, dst_path)
        moved += 1
    except Exception as e:
        print(f"FAILED: {repr(name)} - {e}")
        failed += 1

print(f"MOVED: {moved}")
print(f"FAILED: {failed}")

remaining = os.listdir(SRC)
print(f"AFTER: items in src = {len(remaining)}")
if len(remaining) == 0:
    try:
        os.rename(SRC, SHELL_ARCHIVE)
        print(f"SHELL: moved to {SHELL_ARCHIVE}")
    except Exception as e:
        print(f"SHELL MOVE FAILED: {e}")
else:
    print("SHELL NOT MOVED, remaining items:")
    for r in remaining:
        print(f"  {repr(r)}")

print()
print("=== FINAL CHECK ===")
print(f"scripts/active exists: {os.path.isdir(DST)}")
print(f"scripts/active file count: {len(os.listdir(DST))}")
print(f"src still exists: {os.path.exists(SRC)}")
print(f"shell archive exists: {os.path.exists(SHELL_ARCHIVE)}")