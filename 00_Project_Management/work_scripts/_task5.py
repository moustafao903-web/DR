import os, sys, hashlib
from pathlib import Path
from datetime import datetime

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(r"F:\DR")
lines = []

def out(text=""):
    lines.append(str(text))
    print(text)

def out_rule(char="="):
    out(char * 70)

def sha256_file(path):
    h = hashlib.sha256()
    try:
        with open(path, 'rb') as f:
            for chunk in iter(lambda: f.read(65536), b''):
                h.update(chunk)
    except Exception as e:
        return f"ERROR: {e}"
    return h.hexdigest()

def mtime_iso(path):
    try:
        return datetime.fromtimestamp(path.stat().st_mtime).isoformat()
    except Exception as e:
        return f"ERROR: {e}"

def safe_move(src, dst_parent, dst_name=None):
    """Move src to dst_parent/dst_name. If dst exists, append _DUP."""
    if dst_name is None:
        dst_name = src.name
    dst = dst_parent / dst_name
    if dst.exists():
        base = dst_name
        counter = 1
        while dst.exists():
            dst = dst_parent / f"{base}_DUP{counter}"
            counter += 1
        out(f"  TARGET EXISTS, renamed to: {repr(dst.name)}")
    try:
        os.rename(str(src), str(dst))
        return True, str(dst), None
    except Exception as e:
        return False, None, str(e)

# ================================================================
# PART A: ARCHIVE SAFE FOLDERS
# ================================================================
out_rule()
out("PART A: ARCHIVE SAFE FOLDERS")
out_rule()

archive_root = ROOT / "90_Archive"
old_structure = archive_root / "old_structure"
docx_artifacts = archive_root / "docx_artifacts"

for d in [old_structure, docx_artifacts]:
    if not d.exists():
        try:
            d.mkdir(parents=False, exist_ok=False)
            out(f"CREATED: {repr(str(d))}")
        except Exception as e:
            out(f"ERROR creating {repr(str(d))}: {e}")
    else:
        out(f"EXISTS: {repr(str(d))}")

# Move 5 folders to old_structure
folders_to_old_structure = [
    "WORKSPACE_REORGANIZATION_BACKUP",
    "WORKSPACE_REORGANIZATION_STAGE_A",
    "WORKSPACE_REORGANIZATION_STAGE_B",
    "WORKSPACE_REORGANIZATION_STAGE_C",
    "02_WORKING_ACTIVE",
]

out("\n--- Moving to 90_Archive/old_structure/ ---")
archived_old_structure = []
for fname in folders_to_old_structure:
    src = ROOT / fname
    out(f"\nMoving {repr(fname)}:")
    if not src.exists():
        out(f"  SKIP: source does not exist")
        continue
    ok, dst_path, err = safe_move(src, old_structure)
    if ok:
        out(f"  OK: moved to {repr(dst_path)}")
        archived_old_structure.append(fname)
    else:
        out(f"  ERROR: {err}")

# Move 2 folders to docx_artifacts
folders_to_docx_artifacts = ["_rels", "docProps"]

out("\n--- Moving to 90_Archive/docx_artifacts/ ---")
archived_docx_artifacts = []
for fname in folders_to_docx_artifacts:
    src = ROOT / fname
    out(f"\nMoving {repr(fname)}:")
    if not src.exists():
        out(f"  SKIP: source does not exist")
        continue
    ok, dst_path, err = safe_move(src, docx_artifacts)
    if ok:
        out(f"  OK: moved to {repr(dst_path)}")
        archived_docx_artifacts.append(fname)
    else:
        out(f"  ERROR: {err}")

# ================================================================
# PART B: SHA-256 ON ALL DOCX IN 05_DOCX_THESIS (top level only)
# ================================================================
out_rule()
out("PART B: SHA-256 ON DOCX FILES IN 05_DOCX_THESIS (TOP LEVEL)")
out_rule()

docx_root = ROOT / "05_DOCX_THESIS"
out(f"exists: {docx_root.exists()}, is_dir: {docx_root.is_dir()}")

docx_files = []
if docx_root.exists() and docx_root.is_dir():
    try:
        for item in sorted(docx_root.iterdir(), key=lambda x: x.name):
            if item.is_file() and item.suffix.lower() == '.docx':
                docx_files.append(item)
    except Exception as e:
        out(f"ERROR listing docx files: {e}")

out(f"DOCX files at top level: {len(docx_files)}")
out("")

docx_hashes = {}  # sha256 -> list of filenames
docx_info = []    # list of dicts

for f in docx_files:
    size = f.stat().st_size
    mt = mtime_iso(f)
    h = sha256_file(f)
    docx_info.append({
        'name': f.name,
        'size': size,
        'mtime': mt,
        'sha256': h,
        'path': str(f),
    })
    out(f"FILE: {repr(f.name)}")
    out(f"  size_bytes: {size}")
    out(f"  mtime_iso: {mt}")
    out(f"  sha256_hex: {h}")
    out("")
    if h not in docx_hashes:
        docx_hashes[h] = []
    docx_hashes[h].append(f.name)

# Specific files
out("SPECIFIC FILES CHECK:")
for sname in ["الخطة والاطروحه كامله.docx", "MASTER_THESIS_COMPLETE_DRAFT.docx"]:
    sp = docx_root / sname
    if sp.exists() and sp.is_file():
        size = sp.stat().st_size
        mt = mtime_iso(sp)
        h = sha256_file(sp)
        out(f"  {repr(sname)}: FOUND | size={size} | mtime={mt} | sha256={h}")
    else:
        out(f"  {repr(sname)}: NOT FOUND")

# ================================================================
# PART C: COMPARE WITH 99_Old_Archive_TEMP
# ================================================================
out_rule()
out("PART C: COMPARE DOCX IN 99_Old_Archive_TEMP WITH PART B")
out_rule()

old_archive = ROOT / "99_Old_Archive_TEMP"
chapter_prefixes = [
    "01_التمهيد", "02_الفصل", "03_الفصل", "04_الفصل",
    "05_الفصل", "06_الفصل", "07_الفصل", "08_الفصل",
]

out(f"exists: {old_archive.exists()}, is_dir: {old_archive.is_dir()}")

archive_docx = []
if old_archive.exists() and old_archive.is_dir():
    try:
        for f in old_archive.rglob("*"):
            if f.is_file() and f.suffix.lower() == '.docx':
                for pre in chapter_prefixes:
                    if f.name.startswith(pre):
                        archive_docx.append(f)
                        break
    except Exception as e:
        out(f"ERROR scanning archive: {e}")

out(f"DOCX files matching chapter prefixes in archive: {len(archive_docx)}")
out("")

archive_hashes = {}  # sha256 -> list of (path, size, mtime)
archive_info = []

for f in sorted(archive_docx, key=lambda x: str(x)):
    size = f.stat().st_size
    mt = mtime_iso(f)
    h = sha256_file(f)
    archive_info.append({
        'path': str(f),
        'name': f.name,
        'size': size,
        'mtime': mt,
        'sha256': h,
    })
    out(f"FILE: {repr(str(f))}")
    out(f"  name: {repr(f.name)}")
    out(f"  size: {size}")
    out(f"  mtime: {mt}")
    out(f"  sha256: {h}")
    out("")
    if h not in archive_hashes:
        archive_hashes[h] = []
    archive_hashes[h].append(str(f))

# Group by SHA-256
out("SHA-256 GROUPS IN ARCHIVE:")
for h, paths in sorted(archive_hashes.items(), key=lambda x: len(x[1]), reverse=True):
    identical = len(set(Path(p).name for p in paths)) == 1 and len(paths) > 1
    out(f"  SHA256: {h}")
    out(f"    count: {len(paths)}")
    for p in paths:
        out(f"    - {repr(p)}")
    matches_part_b = h in docx_hashes
    out(f"    matches_part_b_hash: {matches_part_b}")
    if matches_part_b:
        out(f"    identical_to_current: {repr(docx_hashes[h])}")
    out("")

# Identical chapters within 05_DOCX_THESIS
out("DUPLICATE GROUPS WITHIN 05_DOCX_THESIS (same SHA-256):")
dup_groups = {h: names for h, names in docx_hashes.items() if len(names) > 1}
if dup_groups:
    for h, names in sorted(dup_groups.items(), key=lambda x: x[0]):
        out(f"  SHA256: {h}")
        for n in names:
            out(f"    - {repr(n)}")
else:
    out("  None found")

# Compare specific files
out("")
out("SPECIFIC FILE COMPARISON:")
for sname in ["الخطة والاطروحه كامله.docx", "MASTER_THESIS_COMPLETE_DRAFT.docx"]:
    sp = docx_root / sname
    if sp.exists() and sp.is_file():
        h = sha256_file(sp)
        # Find in archive
        found_in_archive = False
        for ai in archive_info:
            if ai['name'] == sname and ai['sha256'] == h:
                found_in_archive = True
                break
        out(f"  {repr(sname)}: hash={h}, found_in_archive_identical={found_in_archive}")
    else:
        out(f"  {repr(sname)}: NOT FOUND in 05_DOCX_THESIS")

# ================================================================
# PART D: SAVE OUTPUT
# ================================================================
out_rule()
out("PART D: SAVE OUTPUT TO FILE")
out_rule()

mgmt_dir = ROOT / "00_Project_Management"
outfile = mgmt_dir / "_task5_sha256.txt"
full_output = "\n".join(lines)
try:
    with open(outfile, 'w', encoding='utf-8-sig') as f:
        f.write(full_output)
    fsize = outfile.stat().st_size
    out(f"OUTPUT WRITTEN TO: {repr(str(outfile))}")
    out(f"OUTPUT FILE SIZE: {fsize} bytes ({fsize / (1024*1024):.4f} MB)")
except Exception as e:
    out(f"ERROR writing output file: {e}")

# ================================================================
# PART E: SUMMARY
# ================================================================
out_rule()
out("PART E: SUMMARY")
out_rule()

out(f"1. Folders archived:")
out(f"   To old_structure: {archived_old_structure}")
out(f"   To docx_artifacts: {archived_docx_artifacts}")
total_archived = len(archived_old_structure) + len(archived_docx_artifacts)
out(f"   Total: {total_archived}")

out(f"\n2. DOCX files at 05_DOCX_THESIS top level: {len(docx_files)}")

out(f"\n3. Duplicate groups within 05_DOCX_THESIS (same SHA-256):")
if dup_groups:
    for h, names in sorted(dup_groups.items(), key=lambda x: x[0]):
        out(f"   SHA256: {h}")
        for n in names:
            out(f"     - {repr(n)}")
else:
    out("   None found")

out(f"\n4. Per-chapter status (01-08):")
for pre in chapter_prefixes:
    matching = [f for f in docx_files if f.name.startswith(pre)]
    if matching:
        hashes = set(sha256_file(f) for f in matching)
        identical = len(hashes) == 1
        out(f"   {pre}*: {len(matching)} file(s), identical_sha256={identical}")
        for f in matching:
            out(f"     - {repr(f.name)} | sha256={sha256_file(f)[:16]}...")
    else:
        out(f"   {pre}*: 0 file(s)")

out(f"\n5. Specific files identical?")
names = ["الخطة والاطروحه كامله.docx", "MASTER_THESIS_COMPLETE_DRAFT.docx"]
hashes_found = []
for sname in names:
    sp = docx_root / sname
    if sp.exists() and sp.is_file():
        h = sha256_file(sp)
        hashes_found.append(h)
        out(f"   {repr(sname)}: sha256={h}")
    else:
        out(f"   {repr(sname)}: NOT FOUND")
if len(hashes_found) == 2:
    out(f"   IDENTICAL: {hashes_found[0] == hashes_found[1]}")
else:
    out(f"   IDENTICAL: N/A (one or both not found)")

out(f"\n6. DOCX copies in 99_Old_Archive_TEMP matching chapter prefixes:")
archive_count = len(archive_docx)
identical_count = 0
unique_count = 0
for ai in archive_info:
    if ai['sha256'] in docx_hashes:
        identical_count += 1
    else:
        unique_count += 1
out(f"   Total matching chapter prefixes: {archive_count}")
out(f"   Identical to Part B hash: {identical_count}")
out(f"   Unique (not in Part B): {unique_count}")

out(f"\nFull detail saved to: {repr(str(outfile))}")
out(f"Output file size: {outfile.stat().st_size} bytes")