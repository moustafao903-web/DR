import os, sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(r"F:\DR")

print("=" * 60)
print("PART A: CREATE ARCHIVE SUBFOLDERS")
print("=" * 60)

archive_root = ROOT / "90_Archive"
subfolders = ["corrupted_legacy", "old_structure", "old_thesis_workspace"]

for sub in subfolders:
    p = archive_root / sub
    print(f"\n--- Creating: {repr(sub)} ---")
    print(f"exists_before: {p.exists()}")
    if p.exists():
        print(f"SKIP: already exists: {repr(sub)}")
        continue
    try:
        p.mkdir(parents=False, exist_ok=False)
        print(f"OK: created {repr(sub)} under 90_Archive")
    except Exception as e:
        print(f"ERROR creating {repr(sub)}: {e}")

print("\n" + "=" * 60)
print("PART B: ARCHIVE 3 CORRUPTED FOLDERS")
print("=" * 60)

corrupted_to_move = []
with os.scandir(ROOT) as entries:
    for entry in entries:
        if not entry.is_dir():
            continue
        name = entry.name
        try:
            name.encode('ascii')
            is_ascii = True
        except UnicodeEncodeError:
            is_ascii = False
        if not is_ascii:
            corrupted_to_move.append(Path(entry.path))

print(f"Found {len(corrupted_to_move)} non-ASCII folders at root:")

for src in corrupted_to_move:
    name = src.name
    dst = archive_root / "corrupted_legacy" / name
    print(f"\n--- Moving corrupted ---")
    print(f"src: {repr(str(src))}")
    print(f"dst: {repr(str(dst))}")
    print(f"exists_before: {src.exists()}, dst_exists_before: {dst.exists()}")
    if dst.exists():
        print(f"SKIP: destination already exists: {repr(dst.name)}")
        continue
    try:
        os.rename(str(src), str(dst))
        print(f"OK: moved corrupted {repr(name)} -> 90_Archive/corrupted_legacy/")
    except Exception as e:
        print(f"ERROR moving {repr(name)}: {e}")

print("\n" + "=" * 60)
print("PART C: ARCHIVE 3 CONFIRMED-EMPTY FOLDERS")
print("=" * 60)

empty_to_move = [
    ("MASTER_RESEARCH_PROJECT", "old_structure"),
    ("09_EXECUTION_ARCHIVE", "old_structure"),
    ("99_Approved_Copy_TEMP", "old_structure"),
]

for folder_name, sub in empty_to_move:
    src = ROOT / folder_name
    dst = archive_root / sub / folder_name
    print(f"\n--- Moving empty ---")
    print(f"src: {repr(str(src))}")
    print(f"dst: {repr(str(dst))}")
    print(f"exists_before: {src.exists()}, dst_exists_before: {dst.exists()}")
    if not src.exists():
        print(f"SKIP: source does not exist: {repr(folder_name)}")
        continue
    if dst.exists():
        print(f"SKIP: destination already exists: {repr(dst.name)}")
        continue
    try:
        os.rename(str(src), str(dst))
        print(f"OK: moved {repr(folder_name)} -> 90_Archive/{sub}/")
    except Exception as e:
        print(f"ERROR moving {repr(folder_name)}: {e}")

print("\n" + "=" * 60)
print("PART D: INSPECT 10 UNKNOWN FOLDERS (READ-ONLY)")
print("=" * 60)

def total_recursive_size(path):
    total = 0
    try:
        for f in path.rglob("*"):
            if f.is_file():
                try:
                    total += f.stat().st_size
                except Exception:
                    pass
    except Exception:
        pass
    return total

def has_extensions(path, exts):
    counts = {ext: 0 for ext in exts}
    try:
        for f in path.rglob("*"):
            if f.is_file():
                suffix = f.suffix.lower()
                for ext in exts:
                    if suffix == ext:
                        counts[ext] += 1
    except Exception:
        pass
    return counts

folders_to_inspect = [
    "02_WORKING_ACTIVE",
    "03_SCRIPTS_TOOLS",
    "04_DATA_REGISTERS",
    "08_AGENT_WORKSPACE",
    "WORKSPACE_REORGANIZATION_BACKUP",
    "WORKSPACE_REORGANIZATION_STAGE_A",
    "WORKSPACE_REORGANIZATION_STAGE_B",
    "WORKSPACE_REORGANIZATION_STAGE_C",
    "100_Final_Files_TEMP",
    "99_Old_Archive_TEMP",
]

for folder_name in folders_to_inspect:
    p = ROOT / folder_name
    print(f"\n{'='*40}")
    print(f"Inspecting: {repr(folder_name)}")
    print(f"{'='*40}")
    print(f"exists: {p.exists()}, is_dir: {p.is_dir()}")
    if not p.exists() or not p.is_dir():
        print("SKIP: not a directory or does not exist")
        continue

    try:
        children = sorted(p.iterdir(), key=lambda x: x.name)
        print(f"children_count: {len(children)}")
        total_size = total_recursive_size(p)
        print(f"total_recursive_size_bytes: {total_size}")
        print("first_10_children:")
        for c in children[:10]:
            tag = "[DIR]" if c.is_dir() else "[FILE]"
            try:
                sz = c.stat().st_size if c.is_file() else 0
                print(f"  {tag} {repr(c.name)} | {sz} bytes")
            except Exception as e:
                print(f"  {tag} {repr(c.name)} | ERROR: {e}")
        ext_counts = has_extensions(p, [".docx", ".pdf", ".json", ".csv", ".xlsx"])
        total_docs = sum(ext_counts.values())
        print(f"doc_extensions_recursive: {ext_counts} (total_docs={total_docs})")
    except Exception as e:
        print(f"ERROR reading: {e}")

print("\n" + "=" * 60)
print("PART E: VERIFY")
print("=" * 60)

all_folders = sorted([p for p in ROOT.iterdir() if p.is_dir()], key=lambda p: p.name)
print(f"\nTotal folder count in F:\\DR\\: {len(all_folders)}")
print("All folder names:")
for p in all_folders:
    print(f"  [DIR] {repr(p.name)}")

corrupted_names = []
with os.scandir(ROOT) as entries:
    for entry in entries:
        if not entry.is_dir():
            continue
        name = entry.name
        try:
            name.encode('ascii')
        except UnicodeEncodeError:
            corrupted_names.append(name)

print(f"\n--- Non-ASCII folders remaining at root: {len(corrupted_names)} ---")
for name in corrupted_names:
    print(f"  STILL PRESENT: {repr(name)}")

if len(corrupted_names) == 0:
    print("CONFIRM: All 3 corrupted folders are GONE from root")

empty_names = ["MASTER_RESEARCH_PROJECT", "09_EXECUTION_ARCHIVE", "99_Approved_Copy_TEMP"]
print(f"\n--- Confirm empty folders GONE from root ---")
for name in empty_names:
    exists = (ROOT / name).exists()
    print(f"  {repr(name)}: exists={exists} {'GONE' if not exists else 'STILL PRESENT'}")

print(f"\n--- Confirm 90_Archive subfolders ---")
for sub in subfolders:
    p = archive_root / sub
    exists = p.exists() and p.is_dir()
    print(f"  {repr(sub)}: exists={exists}")

print(f"\n--- 90_Archive/corrupted_legacy contents ---")
cl = archive_root / "corrupted_legacy"
if cl.exists() and cl.is_dir():
    for c in sorted(cl.iterdir(), key=lambda x: x.name):
        print(f"  [{'DIR' if c.is_dir() else 'FILE'}] {repr(c.name)}")
else:
    print("  (not accessible)")

print(f"\n--- 90_Archive/old_structure contents ---")
os_ = archive_root / "old_structure"
if os_.exists() and os_.is_dir():
    for c in sorted(os_.iterdir(), key=lambda x: x.name):
        print(f"  [{'DIR' if c.is_dir() else 'FILE'}] {repr(c.name)}")
else:
    print("  (not accessible)")