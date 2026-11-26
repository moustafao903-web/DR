import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(r"F:\DR")

print("=" * 60)
print("STEP 1: RENAME 4 ARABIC FOLDERS TO ENGLISH")
print("=" * 60)

renames = [
    (ROOT / "00_إدارة_المشروع", ROOT / "00_Project_Management"),
    (ROOT / "100_الملفات_النهائية", ROOT / "100_Final_Files_TEMP"),
    (ROOT / "99_أرشيف_قديم", ROOT / "99_Old_Archive_TEMP"),
    (ROOT / "النسخة العاملة المعتمدة - مرحلة الإقفال", ROOT / "99_Approved_Copy_TEMP"),
]

for src, dst in renames:
    print(f"\n--- Renaming ---")
    print(f"src: {repr(str(src))}")
    print(f"dst: {repr(str(dst))}")
    if not src.exists():
        print(f"SKIP: source does not exist: {repr(src.name)}")
        continue
    if dst.exists():
        print(f"SKIP: destination already exists: {repr(dst.name)}")
        continue
    try:
        src.rename(dst)
        print(f"OK: renamed {repr(src.name)} -> {repr(dst.name)}")
    except Exception as e:
        print(f"ERROR: {e}")

print("\n" + "=" * 60)
print("STEP 2: INSPECT 3 CORRUPTED FOLDERS (DO NOT RENAME)")
print("=" * 60)

corrupted = [
    ROOT / "رسالة دCTOR",
    ROOT / "رسالة دCTORAH",
    ROOT / "╪▒╪د┘\x84╪ر ╪»CTOR",
]

for p in corrupted:
    print(f"\n--- Inspecting ---")
    print(f"path: {repr(str(p))}")
    print(f"exists: {p.exists()}")
    print(f"is_dir: {p.is_dir()}")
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
                    print(f"  {tag} {repr(c.name)} | {sz} bytes")
                except Exception as e:
                    print(f"  {tag} {repr(c.name)} | ERROR: {e}")
        except Exception as e:
            print(f"ERROR reading: {e}")
    else:
        print("NOT A DIRECTORY OR DOES NOT EXIST")

print("\n" + "=" * 60)
print("STEP 3: LIST ALL FOLDERS IN F:\\DR\\ AFTER RENAMES")
print("=" * 60)

folders = sorted([p for p in ROOT.iterdir() if p.is_dir()], key=lambda p: p.name)
print(f"folder_count: {len(folders)}")
for p in folders:
    print(f"  [DIR] {repr(p.name)}")

print("\n" + "=" * 60)
print("STEP 4: CONFIRM 4 OLD ARABIC NAMES ARE GONE")
print("=" * 60)

old_names = [
    "00_إدارة_المشروع",
    "100_الملفات_النهائية",
    "99_أرشيف_قديم",
    "النسخة العاملة المعتمدة - مرحلة الإقفال",
]
existing_names = {p.name for p in folders}
for old in old_names:
    if old in existing_names:
        print(f"STILL EXISTS (NOT RENAMED): {repr(old)}")
    else:
        print(f"GONE (renamed successfully): {repr(old)}")