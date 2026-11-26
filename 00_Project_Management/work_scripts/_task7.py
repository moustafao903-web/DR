import os, sys, shutil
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
# PART A: MOVE 5 LEFTOVER FILES FROM 05_DOCX_THESIS
# ================================================================
out_rule()
out("PART A: MOVE 5 LEFTOVER FILES FROM 05_DOCX_THESIS")
out_rule()

docx_root = ROOT / "05_DOCX_THESIS"

part_a_moves = [
    ('02_الفصل_السابع_بهوامش_سفلية_رسمية.docx',
     ROOT / "05_Chapter_Evidence" / "CH07_Symbolic_Imaginary_System" / "04_Reviews"),
    ('.~lock.الفصل الثامن نسخه نها~ئيه.docx#',
     ROOT / "90_Archive" / "05_DOCX_THESIS_old"),
    ('.~lock.مراجع الفصل 8.docx#',
     ROOT / "90_Archive" / "05_DOCX_THESIS_old"),
    ('.~lock.مسودة الفصل 8.docx#',
     ROOT / "90_Archive" / "05_DOCX_THESIS_old"),
    ('تقرير توثيق المراجع الشامل والموحد لأطروحة الدكتوراه.odt',
     ROOT / "03_Sources_and_References"),
]

for fname, dst_dir in part_a_moves:
    src = docx_root / fname
    out(f"\nMoving {repr(fname)} -> {repr(str(dst_dir))}:")
    if not src.exists():
        out(f"  MISSING: source not found")
        continue
    ok, dst_path, err = move_with_dup(src, dst_dir)
    if ok:
        out(f"  OK: moved to {repr(dst_path)}")
    else:
        out(f"  ERROR: {err}")

# ================================================================
# PART B: VERIFY 05_DOCX_THESIS IS EMPTY, THEN ARCHIVE SHELL
# ================================================================
out_rule()
out("PART B: VERIFY 05_DOCX_THESIS IS EMPTY, THEN ARCHIVE SHELL")
out_rule()

remaining_items = []
if docx_root.exists() and docx_root.is_dir():
    for item in sorted(docx_root.iterdir(), key=lambda x: x.name):
        remaining_items.append(item.name)

out(f"Remaining items in 05_DOCX_THESIS: {len(remaining_items)}")
for name in remaining_items:
    out(f"  {repr(name)}")

if len(remaining_items) == 0:
    archive_shell = ROOT / "90_Archive" / "05_DOCX_THESIS_SHELL"
    out(f"\n05_DOCX_THESIS is empty. Moving shell to archive:")
    out(f"  src: {repr(str(docx_root))}")
    out(f"  dst: {repr(str(archive_shell))}")
    if archive_shell.exists():
        out(f"  SKIP: destination already exists: {repr(archive_shell.name)}")
    else:
        try:
            shutil.move(str(docx_root), str(archive_shell))
            out(f"  OK: moved empty shell to {repr(str(archive_shell))}")
        except Exception as e:
            out(f"  ERROR moving shell: {e}")
else:
    out(f"\n05_DOCX_THESIS is NOT empty. Shell folder will NOT be moved.")

# ================================================================
# PART C: FULL INVENTORY OF 04_DATA_REGISTERS
# ================================================================
out_rule()
out("PART C: FULL INVENTORY OF 04_DATA_REGISTERS")
out_rule()

reg_root = ROOT / "04_DATA_REGISTERS"
reg_items = []
total_size = 0

if reg_root.exists() and reg_root.is_dir():
    for item in sorted(reg_root.iterdir(), key=lambda x: x.name):
        tag = "[DIR]" if item.is_dir() else "[FILE]"
        try:
            sz = item.stat().st_size if item.is_file() else 0
            total_size += sz if item.is_file() else 0
        except Exception:
            sz = 0
        reg_items.append((tag, item.name, sz))
        out(f"  {tag} {repr(item.name)} | {sz} bytes")
else:
    out("  04_DATA_REGISTERS does not exist")

total_files = sum(1 for t, n, s in reg_items if t == "[FILE]")
total_folders = sum(1 for t, n, s in reg_items if t == "[DIR]")
total_size_mb = total_size / (1024 * 1024)

out(f"\n--- Summary ---")
out(f"  Total items: {len(reg_items)}")
out(f"  Total files: {total_files}")
out(f"  Total folders: {total_folders}")
out(f"  Total size: {total_size} bytes ({total_size_mb:.4f} MB)")

# ================================================================
# PART D: CLASSIFY AND MOVE 04_DATA_REGISTERS
# ================================================================
out_rule()
out("PART D: CLASSIFY AND MOVE 04_DATA_REGISTERS")
out_rule()

# Create target subfolders
target_dirs = {
    "registers": ROOT / "00_Project_Management" / "Registers",
    "text_witnesses": ROOT / "02_Text_and_Witnesses",
    "sources_refs": ROOT / "03_Sources_and_References",
    "methodology": ROOT / "04_Methodology_and_Analysis",
    "g0": ROOT / "06_Stage_Records" / "G0_Initial",
    "g1": ROOT / "06_Stage_Records" / "G1_Diagnosis",
    "g2": ROOT / "06_Stage_Records" / "G2_Research_Identity",
    "g3": ROOT / "06_Stage_Records" / "G3_Methodology",
    "g4": ROOT / "06_Stage_Records" / "G4_Verification",
    "g5": ROOT / "06_Stage_Records" / "G5_Diagnostics",
}

for key, dpath in target_dirs.items():
    try:
        dpath.mkdir(parents=True, exist_ok=True)
        out(f"  OK: created/verified {repr(str(dpath))}")
    except Exception as e:
        out(f"  ERROR creating {repr(str(dpath))}: {e}")

# Classification rules
def classify(name):
    n = name.lower()
    # R1
    if n.startswith('g0-002_asset'):
        return ('R1', target_dirs["g0"])
    # R2
    if n.startswith('g0-') or n.startswith('g0_'):
        return ('R2', target_dirs["g0"])
    # R3
    if n.startswith('g1-') or n.startswith('g1_'):
        return ('R3', target_dirs["g1"])
    # R4
    if n.startswith('g2-') or n.startswith('g2_'):
        return ('R4', target_dirs["g2"])
    # R5
    if n.startswith('g3-') or n.startswith('g3_'):
        return ('R5', target_dirs["g3"])
    # R6
    if n.startswith('g4-') or n.startswith('g4_'):
        return ('R6', target_dirs["g4"])
    # R7
    if n.startswith('g5-') or n.startswith('g5_'):
        return ('R7', target_dirs["g5"])
    # R8
    if n.startswith('execution_report_g') or n.startswith('exec_summary_g'):
        return ('R8', target_dirs["g0"])
    # R9
    if (n.startswith('file_inventory') or n.startswith('file_sha256') or
        n.startswith('file_integrity') or n.startswith('file_status') or
        n.startswith('file_inventory_raw')):
        return ('R9', target_dirs["registers"])
    # R10
    if n.startswith('content_duplicates') or n.startswith('delete_duplicates'):
        return ('R10', target_dirs["registers"])
    # R11
    if (n.startswith('approval_gate') or n.startswith('baseline_verification') or
        n.startswith('change_history') or n.startswith('environment_check') or
        n.startswith('anomalies_report') or n.startswith('execution_report') and not n.startswith('execution_report_g')):
        return ('R11', target_dirs["registers"])
    # R12
    if (n.startswith('bibliography') or n.startswith('core_research_sources') or
        n.startswith('approved_library') or n.startswith('book_mapping') or
        n.startswith('final_library') or n.startswith('full_references') or
        n.startswith('sources_') or n.startswith('library_')):
        return ('R12', target_dirs["sources_refs"])
    # R13
    if (n.startswith('attribution_evidence') or n.startswith('poetry') or
        n.startswith('poetic') or n.startswith('witness')):
        return ('R13', target_dirs["text_witnesses"])
    # R14
    if (n.startswith('chapter_structure') or n.startswith('final_thesis_structure') or
        n.startswith('docx_analysis') or n.startswith('methodology') or
        n.startswith('cultural_')):
        return ('R14', target_dirs["methodology"])
    # R15
    if name == 'AGENTS.md' or name == 'AGENT_EXECUTION_PLAN.md':
        return ('R15', ROOT / "00_Project_Management")
    # R16
    return ('R16_UNCLASSIFIED', None)

# Collect files only (not folders) at top level
reg_files = []
if reg_root.exists() and reg_root.is_dir():
    for item in sorted(reg_root.iterdir(), key=lambda x: x.name):
        if item.is_file():
            reg_files.append(item)

unclassified = []
moved_count = 0

out(f"\n--- Classifying {len(reg_files)} files ---")
for f in reg_files:
    fname = f.name
    rule, dst_dir = classify(fname)
    out(f"\n  {repr(fname)} -> {rule}")
    if dst_dir is None:
        unclassified.append(f)
        out(f"    UNCLASSIFIED")
    else:
        ok, dst_path, err = move_with_dup(f, dst_dir)
        if ok:
            out(f"    MOVED to {repr(str(dst_dir))}")
            moved_count += 1
        else:
            out(f"    ERROR: {err}")
            unclassified.append(f)

out(f"\n--- Classification summary ---")
out(f"  Total files processed: {len(reg_files)}")
out(f"  Moved: {moved_count}")
out(f"  Unclassified: {len(unclassified)}")

# ================================================================
# PART E: MOVE UNCLASSIFIED TO 98_Unclassified
# ================================================================
out_rule()
out("PART E: MOVE UNCLASSIFIED TO 98_Unclassified")
out_rule()

unclassified_dir = ROOT / "98_Unclassified"
try:
    unclassified_dir.mkdir(parents=True, exist_ok=True)
    out(f"  OK: created/verified {repr(str(unclassified_dir))}")
except Exception as e:
    out(f"  ERROR creating {repr(str(unclassified_dir))}: {e}")

for f in unclassified:
    src = f
    out(f"\nMoving unclassified {repr(src.name)} -> 98_Unclassified\\:")
    ok, dst_path, err = move_with_dup(src, unclassified_dir)
    if ok:
        out(f"  OK: moved to {repr(dst_path)}")
    else:
        out(f"  ERROR: {err}")

# Write REASON.txt
ts = datetime.now().isoformat()
reason_text = f"Unclassified from 04_DATA_REGISTERS on {ts}\n"
reason_text += f"Reason: filename did not match any classification rule\n\n"
for f in unclassified:
    reason_text += f"{f.name}\n"

reason_path = unclassified_dir / "REASON.txt"
try:
    with open(reason_path, 'w', encoding='utf-8') as rf:
        rf.write(reason_text)
    out(f"\n  WROTE REASON.txt to {repr(str(reason_path))}")
except Exception as e:
    out(f"\n  ERROR writing REASON.txt: {e}")

# ================================================================
# PART F: VERIFY
# ================================================================
out_rule()
out("PART F: VERIFY")
out_rule()

# 1. Count remaining in 04_DATA_REGISTERS
out(f"\n--- 1. Remaining items in 04_DATA_REGISTERS ---")
reg_remaining = []
if reg_root.exists() and reg_root.is_dir():
    for item in sorted(reg_root.iterdir(), key=lambda x: x.name):
        reg_remaining.append(item.name)
out(f"  Count: {len(reg_remaining)}")
for name in reg_remaining:
    out(f"    {repr(name)}")

if len(reg_remaining) == 0:
    archive_reg_shell = ROOT / "90_Archive" / "04_DATA_REGISTERS_SHELL"
    out(f"\n  04_DATA_REGISTERS is empty. Moving shell to archive:")
    out(f"    src: {repr(str(reg_root))}")
    out(f"    dst: {repr(str(archive_reg_shell))}")
    if archive_reg_shell.exists():
        out(f"    SKIP: destination already exists: {repr(archive_reg_shell.name)}")
    else:
        try:
            shutil.move(str(reg_root), str(archive_reg_shell))
            out(f"    OK: moved empty shell to {repr(str(archive_reg_shell))}")
        except Exception as e:
            out(f"    ERROR moving shell: {e}")
else:
    out(f"\n  04_DATA_REGISTERS does not exist or is not accessible")

# 2. Count files in each target folder
out(f"\n--- 2. File counts in target folders ---")

def count_files_in_dir(dpath):
    if not dpath.exists() or not dpath.is_dir():
        return 0
    return len([f for f in dpath.iterdir() if f.is_file()])

target_counts = {
    "00_Project_Management\\Registers": target_dirs["registers"],
    "02_Text_and_Witnesses": target_dirs["text_witnesses"],
    "03_Sources_and_References": target_dirs["sources_refs"],
    "04_Methodology_and_Analysis": target_dirs["methodology"],
    "06_Stage_Records\\G0_Initial": target_dirs["g0"],
    "06_Stage_Records\\G1_Diagnosis": target_dirs["g1"],
    "06_Stage_Records\\G2_Research_Identity": target_dirs["g2"],
    "06_Stage_Records\\G3_Methodology": target_dirs["g3"],
    "06_Stage_Records\\G4_Verification": target_dirs["g4"],
    "06_Stage_Records\\G5_Diagnostics": target_dirs["g5"],
    "98_Unclassified": unclassified_dir,
}

for label, dpath in target_counts.items():
    cnt = count_files_in_dir(dpath)
    out(f"  {label}: {cnt} file(s)")

# 3. Save output to file
out_rule()
out("SAVE OUTPUT TO FILE")
out_rule()

mgmt_dir = ROOT / "00_Project_Management"
outfile = mgmt_dir / "_task7_log.txt"
full_output = "\n".join(lines)
try:
    with open(outfile, 'w', encoding='utf-8-sig') as f:
        f.write(full_output)
    fsize = outfile.stat().st_size
    out(f"OUTPUT WRITTEN TO: {repr(str(outfile))}")
    out(f"OUTPUT FILE SIZE: {fsize} bytes ({fsize / (1024*1024):.4f} MB)")
except Exception as e:
    out(f"ERROR writing output file: {e}")