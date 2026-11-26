import os, sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(r"F:\DR")

# The 4 already-renamed folders (old Arabic names that should be gone)
ALREADY_RENAMED_OLD = [
    "00_إدارة_المشروع",
    "100_الملفات_النهائية",
    "99_أرشيف_قديم",
    "النسخة العاملة المعتمدة - مرحلة الإقفال",
]

print("=" * 60)
print("PART A: INSPECT 3 CORRUPTED (NON-ASCII) FOLDERS")
print("=" * 60)

non_ascii_folders = []

with os.scandir(ROOT) as entries:
    for entry in entries:
        if not entry.is_dir():
            continue
        name = entry.name
        # Check if ASCII-only
        try:
            name.encode('ascii')
            is_ascii = True
        except UnicodeEncodeError:
            is_ascii = False
        if not is_ascii:
            # Exclude the 4 already-renamed ones (verify they are gone)
            if name in ALREADY_RENAMED_OLD:
                print(f"\n[VERIFY] Old Arabic folder STILL EXISTS (should be gone): {repr(name)}")
                continue
            non_ascii_folders.append(Path(entry.path))

print(f"\nNon-ASCII folders found (excluding renamed): {len(non_ascii_folders)}")

for p in non_ascii_folders:
    name = p.name
    print("\n" + "-" * 50)
    print(f"repr(name): {repr(name)}")
    print(f"utf-8 hex: {name.encode('utf-8').hex()}")
    try:
        cp437_decoded = name.encode('cp437').decode('utf-8', errors='replace')
        print(f"cp437->utf-8: {repr(cp437_decoded)}")
    except Exception as e:
        print(f"cp437->utf-8 ERROR: {e}")
    print(f"full_path: {repr(str(p))}")
    print(f"exists: {p.exists()}, is_dir: {p.is_dir()}")

    if p.exists() and p.is_dir():
        try:
            children = sorted(p.iterdir(), key=lambda x: x.name)
            print(f"children_count: {len(children)}")
            total_size = 0
            for child in p.rglob("*"):
                try:
                    if child.is_file():
                        total_size += child.stat().st_size
                except Exception:
                    pass
            print(f"total_size_bytes: {total_size}")
            print("first_10_children:")
            for c in children[:10]:
                tag = "[DIR]" if c.is_dir() else "[FILE]"
                try:
                    sz = c.stat().st_size if c.is_file() else 0
                    child_repr = repr(c.name)
                    # Check if child name is non-ASCII
                    child_non_ascii = False
                    try:
                        c.name.encode('ascii')
                    except UnicodeEncodeError:
                        child_non_ascii = True
                    if child_non_ascii:
                        child_repr += f"  <-- NON-ASCII child (utf-8 hex: {c.name.encode('utf-8').hex()})"
                    print(f"  {tag} {child_repr} | {sz} bytes")
                except Exception as e:
                    print(f"  {tag} {repr(c.name)} | ERROR: {e}")
        except Exception as e:
            print(f"ERROR reading children: {e}")
    else:
        print("NOT ACCESSIBLE AS DIRECTORY")

print("\n" + "=" * 60)
print("PART B: CREATE 9 MISSING TARGET FOLDERS")
print("=" * 60)

target_folders = [
    "01_Thesis",
    "02_Text_and_Witnesses",
    "03_Sources_and_References",
    "04_Methodology_and_Analysis",
    "05_Chapter_Evidence",
    "06_Stage_Records",
    "07_Final_Submission",
    "90_Archive",
    "98_Unclassified",
]

for folder_name in target_folders:
    p = ROOT / folder_name
    print(f"\n--- Creating: {repr(folder_name)} ---")
    print(f"exists_before: {p.exists()}")
    if p.exists():
        print(f"SKIP: already exists: {repr(folder_name)}")
        continue
    try:
        p.mkdir(parents=False, exist_ok=False)
        print(f"OK: created {repr(folder_name)}")
    except Exception as e:
        print(f"ERROR creating {repr(folder_name)}: {e}")

print("\n" + "=" * 60)
print("PART C: VERIFY")
print("=" * 60)

# List all folders
all_folders = sorted([p for p in ROOT.iterdir() if p.is_dir()], key=lambda p: p.name)
print(f"\nTotal folder count in F:\\DR\\: {len(all_folders)}")
print("All folder names:")
for p in all_folders:
    print(f"  [DIR] {repr(p.name)}")

# Confirm each of the 9 target folders exists
print("\n--- Confirm 9 target folders exist ---")
for folder_name in target_folders:
    p = ROOT / folder_name
    exists = p.exists() and p.is_dir()
    print(f"  {repr(folder_name)}: exists={exists}")

# Confirm 00_Project_Management still exists
p_mgmt = ROOT / "00_Project_Management"
print(f"\n00_Project_Management exists: {p_mgmt.exists() and p_mgmt.is_dir()}")

# Count non-ASCII folders remaining
remaining_non_ascii = []
for p in all_folders:
    try:
        p.name.encode('ascii')
    except UnicodeEncodeError:
        remaining_non_ascii.append(p.name)
print(f"\nNon-ASCII folders remaining: {len(remaining_non_ascii)}")
for name in remaining_non_ascii:
    print(f"  {repr(name)}")