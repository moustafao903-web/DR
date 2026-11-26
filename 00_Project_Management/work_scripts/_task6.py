import os, sys, shutil
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(r"F:\DR")
lines = []

def out(text=""):
    lines.append(str(text))
    print(text)

def out_rule(char="="):
    out(char * 70)

def move_with_dup(src, dst_dir):
    """Move src to dst_dir. If dst exists, append _dup{counter} before extension."""
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst = dst_dir / src.name
    if dst.exists():
        stem = src.stem
        suffix = src.suffix
        counter = 1
        while dst.exists():
            dst = dst_dir / f"{stem}_dup{counter}{suffix}"
            counter += 1
        out(f"  DUPLICATE, renamed to: {repr(dst.name)}")
    try:
        shutil.move(str(src), str(dst))
        return True, str(dst), None
    except Exception as e:
        return False, None, str(e)

# ================================================================
# PART A: CREATE FOLDER STRUCTURE
# ================================================================
out_rule()
out("PART A: CREATE FOLDER STRUCTURE")
out_rule()

chapter_evidence = ROOT / "05_Chapter_Evidence"
subfolders = ["01_Draft", "02_Witnesses", "03_Analyses", "04_Reviews", "05_Approved"]

chapter_map = {
    "CH00_Preliminary": subfolders,
    "CH01_Religious_System": subfolders,
    "CH02_Social_Ethical_System": subfolders,
    "CH03_Political_System": subfolders,
    "CH04_Economic_System": subfolders,
    "CH05_Tribal_System": subfolders,
    "CH06_Gender_Power_System": subfolders,
    "CH07_Symbolic_Imaginary_System": subfolders,
    "CH08_Civilizational_System": subfolders,
}

for ch_name, subs in chapter_map.items():
    ch_path = chapter_evidence / ch_name
    out(f"\nCreating {repr(ch_name)}:")
    try:
        ch_path.mkdir(parents=True, exist_ok=True)
        out(f"  OK: created {repr(ch_name)}")
    except Exception as e:
        out(f"  ERROR creating {repr(ch_name)}: {e}")
    for sub in subs:
        sub_path = ch_path / sub
        try:
            sub_path.mkdir(parents=True, exist_ok=True)
            out(f"  OK: created {repr(ch_name)}\\{repr(sub)}")
        except Exception as e:
            out(f"  ERROR creating {repr(ch_name)}\\{repr(sub)}: {e}")

# ================================================================
# PART B: MOVE CHAPTER DOCX (8 files) TO 01_Draft\
# ================================================================
out_rule()
out("PART B: MOVE CHAPTER DOCX FILES TO 01_Draft\\")
out_rule()

docx_root = ROOT / "05_DOCX_THESIS"

chapter_moves = [
    ('01_التمهيد_التوثيقي_والمنهجي.docx', 'CH00_Preliminary', '01_Draft'),
    ('02_الفصل_الأول_النسق_الديني.docx', 'CH01_Religious_System', '01_Draft'),
    ('03_الفصل_الثاني_النسق_الاجتماعي_والأخلاقي.docx', 'CH02_Social_Ethical_System', '01_Draft'),
    ('04_الفصل_الثالث_النسق_السياسي.docx', 'CH03_Political_System', '01_Draft'),
    ('05_الفصل_الرابع_النسق_الاقتصادي.docx', 'CH04_Economic_System', '01_Draft'),
    ('06_الفصل_الخامس_النسق_القبلي_المضمر.docx', 'CH05_Tribal_System', '01_Draft'),
    ('07_الفصل_السادس_النسق_الذكوري_وتمثلات_السلطة.docx', 'CH06_Gender_Power_System', '01_Draft'),
    ('08_الفصل_السابع_المخيال_الرمزي_واستدعاء_النموذج_الأعلى.docx', 'CH07_Symbolic_Imaginary_System', '01_Draft'),
]

out("\n--- Moving 8 chapter files ---")
for fname, ch, sub in chapter_moves:
    src = docx_root / fname
    dst_dir = chapter_evidence / ch / sub
    out(f"\nMoving {repr(fname)} -> {repr(ch)}\\{repr(sub)}:")
    if not src.exists():
        out(f"  MISSING: source not found")
        continue
    ok, dst_path, err = move_with_dup(src, dst_dir)
    if ok:
        out(f"  OK: moved to {repr(dst_path)}")
    else:
        out(f"  ERROR: {err}")

# Chapter 8 drafts to CH08_Civilizational_System\01_Draft\
out("\n--- Moving chapter 8 drafts to CH08_Civilizational_System\\01_Draft\\ ---")
ch8_drafts = ['مسودة الفصل 8.docx']
ch8_dst = chapter_evidence / "CH08_Civilizational_System" / "01_Draft"
for fname in ch8_drafts:
    src = docx_root / fname
    out(f"\nMoving {repr(fname)} -> CH08_Civilizational_System\\01_Draft\\:")
    if not src.exists():
        out(f"  MISSING: source not found")
        continue
    ok, dst_path, err = move_with_dup(src, ch8_dst)
    if ok:
        out(f"  OK: moved to {repr(dst_path)}")
    else:
        out(f"  ERROR: {err}")

# References to witnesses
out("\n--- Moving references to 02_Witnesses\\ ---")
ref_moves = [
    ('مراجع الفصل 8.docx', 'CH08_Civilizational_System', '02_Witnesses'),
    ('مراجع الفصل السادس .docx', 'CH06_Gender_Power_System', '02_Witnesses'),
]
for fname, ch, sub in ref_moves:
    src = docx_root / fname
    dst_dir = chapter_evidence / ch / sub
    out(f"\nMoving {repr(fname)} -> {repr(ch)}\\{repr(sub)}:")
    if not src.exists():
        out(f"  MISSING: source not found")
        continue
    ok, dst_path, err = move_with_dup(src, dst_dir)
    if ok:
        out(f"  OK: moved to {repr(dst_path)}")
    else:
        out(f"  ERROR: {err}")

# ================================================================
# PART C: MOVE COMBINED DRAFTS TO 01_Thesis
# ================================================================
out_rule()
out("PART C: MOVE COMBINED DRAFTS TO 01_Thesis")
out_rule()

thesis_dir = ROOT / "01_Thesis"

combined_drafts = [
    'الخطة والاطروحه كامله.docx',
    'MASTER_THESIS_COMPLETE_DRAFT.docx',
]

out("\n--- Moving combined drafts ---")
for fname in combined_drafts:
    src = docx_root / fname
    out(f"\nMoving {repr(fname)} -> 01_Thesis\\:")
    if not src.exists():
        out(f"  MISSING: source not found")
        continue
    ok, dst_path, err = move_with_dup(src, thesis_dir)
    if ok:
        out(f"  OK: moved to {repr(dst_path)}")
    else:
        out(f"  ERROR: {err}")

# ================================================================
# PART D: MOVE G1-G5 REPORTS TO 06_Stage_Records
# ================================================================
out_rule()
out("PART D: MOVE G1-G5 REPORTS TO 06_Stage_Records")
out_rule()

stage_records = ROOT / "06_Stage_Records"

stage_subfolders = {
    "G1_Diagnosis": [],
    "G2_Research_Identity": [],
    "G3_Methodology": [],
    "G4_Verification": [],
    "G5_Diagnostics": [],
}

for sub in stage_subfolders:
    sp = stage_records / sub
    try:
        sp.mkdir(parents=True, exist_ok=True)
        out(f"  OK: created {repr(sub)}")
    except Exception as e:
        out(f"  ERROR creating {repr(sub)}: {e}")

# Map prefixes to target folders
prefix_map = [
    ('G1_', 'G1_Diagnosis'),
    ('G2_', 'G2_Research_Identity'),
    ('G3_', 'G3_Methodology'),
    ('G4_', 'G4_Verification'),
    ('G5_', 'G5_Diagnostics'),
]

# Special file mappings
special_map = {
    'MASTER_AUDIT_V1.docx': 'G1_Diagnosis',
    'PROJECT_FINAL_VALIDATION_REPORT.docx': 'G5_Diagnostics',
    'REFERENCE_VERSION_FINAL_VERIFICATION.docx': 'G5_Diagnostics',
    'G2_FINAL_CORRECTED_DIRECT_STUDIES_ANALYSIS.docx': 'G2_Research_Identity',
}

out("\n--- Scanning for G1-G5 report files ---")
g_files = []
if docx_root.exists() and docx_root.is_dir():
    for item in sorted(docx_root.iterdir(), key=lambda x: x.name):
        if item.is_file() and item.suffix.lower() == '.docx':
            g_files.append(item)

out(f"Found {len(g_files)} DOCX files in 05_DOCX_THESIS")

# Track which files are already moved (by special names or prefix)
moved_special = set()

for f in g_files:
    fname = f.name
    target = None
    # Check special map first
    if fname in special_map:
        target = special_map[fname]
        moved_special.add(fname)
    else:
        for prefix, target_folder in prefix_map:
            if fname.startswith(prefix):
                target = target_folder
                break

    if target:
        dst_dir = stage_records / target
        out(f"\nMoving {repr(fname)} -> 06_Stage_Records\\{repr(target)}:")
        ok, dst_path, err = move_with_dup(f, dst_dir)
        if ok:
            out(f"  OK: moved to {repr(dst_path)}")
        else:
            out(f"  ERROR: {err}")

# ================================================================
# PART E: ARCHIVE OLD/SUPERSEDED DRAFTS
# ================================================================
out_rule()
out("PART E: ARCHIVE OLD/SUPERSEDED DRAFTS")
out_rule()

archive_old = ROOT / "90_Archive" / "05_DOCX_THESIS_old"

archive_patterns = [
    'الباب الثاني',
    'الفصل الثالث٣',
    'الفصل الرابع النسق الاقتصادي',
    'النسق الديني.docx',
    'تقسيم الرسالة',
    'رسالة الدكتوراه  المادة الأولية',
    'مسوده الفصل 7',
    '-خطة البحث',
    '01_النسخة_المرجعية_المطهرة',
]

archive_prefixes = [
    '.~lock.',
    'Microsoft Word Document',
]

archive_non_docx = ['files_list.txt']

out(f"\nCreating archive directory: {repr(str(archive_old))}")
try:
    archive_old.mkdir(parents=True, exist_ok=True)
    out(f"  OK: created {repr(str(archive_old))}")
except Exception as e:
    out(f"  ERROR creating archive: {e}")

out("\n--- Scanning remaining DOCX files for archiving ---")
archived_count = 0
archived_names = []

if docx_root.exists() and docx_root.is_dir():
    for item in sorted(docx_root.iterdir(), key=lambda x: x.name):
        if not item.is_file():
            continue
        fname = item.name
        should_archive = False

        if fname.endswith('.docx'):
            # Check patterns
            for pat in archive_patterns:
                if pat in fname:
                    should_archive = True
                    break
            # Check prefixes
            if not should_archive:
                for pre in archive_prefixes:
                    if fname.startswith(pre):
                        should_archive = True
                        break

        if should_archive:
            out(f"\nArchiving {repr(fname)} -> 90_Archive\\05_DOCX_THESIS_old\\:")
            ok, dst_path, err = move_with_dup(item, archive_old)
            if ok:
                out(f"  OK: moved to {repr(dst_path)}")
                archived_count += 1
                archived_names.append(fname)
            else:
                out(f"  ERROR: {err}")

# Also archive non-DOCX files
out(f"\n--- Archiving non-DOCX files ---")
for fname in archive_non_docx:
    src = docx_root / fname
    if not src.exists():
        out(f"\n  {repr(fname)}: NOT FOUND, skipping")
        continue
    out(f"\nArchiving {repr(fname)} -> 90_Archive\\05_DOCX_THESIS_old\\:")
    ok, dst_path, err = move_with_dup(src, archive_old)
    if ok:
        out(f"  OK: moved to {repr(dst_path)}")
        archived_count += 1
        archived_names.append(fname)
    else:
        out(f"  ERROR: {err}")

out(f"\nTotal archived: {archived_count}")

# ================================================================
# PART F: VERIFY AND REPORT
# ================================================================
out_rule()
out("PART F: VERIFY AND REPORT")
out_rule()

# 1. DOCX files still in 05_DOCX_THESIS top level
out("\n--- 1. Remaining DOCX in 05_DOCX_THESIS top level ---")
remaining = []
if docx_root.exists() and docx_root.is_dir():
    for item in sorted(docx_root.iterdir(), key=lambda x: x.name):
        if item.is_file() and item.suffix.lower() == '.docx':
            remaining.append(item.name)
out(f"Count: {len(remaining)}")
for name in remaining:
    out(f"  {repr(name)}")

# 2. Tree of 05_Chapter_Evidence (depth 2)
out("\n--- 2. Tree of 05_Chapter_Evidence (depth 2) ---")
for ch_name in sorted(chapter_map.keys()):
    ch_path = chapter_evidence / ch_name
    out(f"\n  {ch_name}:")
    for sub in subfolders:
        sub_path = ch_path / sub
        count = 0
        if sub_path.exists() and sub_path.is_dir():
            count = len([f for f in sub_path.iterdir() if f.is_file()])
        out(f"    {sub}: {count} file(s)")

# 3. Tree of 01_Thesis
out("\n--- 3. Tree of 01_Thesis ---")
if thesis_dir.exists() and thesis_dir.is_dir():
    thesis_files = sorted([f for f in thesis_dir.iterdir() if f.is_file()], key=lambda x: x.name)
    out(f"  File count: {len(thesis_files)}")
    for f in thesis_files:
        out(f"    [FILE] {repr(f.name)} | {f.stat().st_size} bytes")
else:
    out("  01_Thesis does not exist")

# 4. Tree of 06_Stage_Records
out("\n--- 4. Tree of 06_Stage_Records ---")
if stage_records.exists() and stage_records.is_dir():
    for sub in sorted(stage_subfolders.keys()):
        sp = stage_records / sub
        count = 0
        if sp.exists() and sp.is_dir():
            count = len([f for f in sp.iterdir() if f.is_file()])
        out(f"  {sub}: {count} file(s)")
else:
    out("  06_Stage_Records does not exist")

# 5. Count of files moved to archive
out(f"\n--- 5. Files archived to 90_Archive\\05_DOCX_THESIS_old\\ ---")
out(f"  Count: {archived_count}")
for name in archived_names:
    out(f"    {repr(name)}")

# 6. Whether 05_DOCX_THESIS is empty
out(f"\n--- 6. Is 05_DOCX_THESIS empty? ---")
all_remaining = []
if docx_root.exists() and docx_root.is_dir():
    for item in docx_root.iterdir():
        all_remaining.append(item.name)
out(f"  Total items remaining: {len(all_remaining)}")
for name in all_remaining:
    out(f"    {repr(name)}")
if len(all_remaining) == 0:
    out("  05_DOCX_THESIS is EMPTY")
else:
    out("  05_DOCX_THESIS has leftovers")

# ================================================================
# PART D (of task): SAVE OUTPUT TO FILE
# ================================================================
out_rule()
out("SAVE OUTPUT TO FILE")
out_rule()

mgmt_dir = ROOT / "00_Project_Management"
outfile = mgmt_dir / "_task6_log.txt"
full_output = "\n".join(lines)
try:
    with open(outfile, 'w', encoding='utf-8-sig') as f:
        f.write(full_output)
    fsize = outfile.stat().st_size
    out(f"OUTPUT WRITTEN TO: {repr(str(outfile))}")
    out(f"OUTPUT FILE SIZE: {fsize} bytes ({fsize / (1024*1024):.4f} MB)")
except Exception as e:
    out(f"ERROR writing output file: {e}")