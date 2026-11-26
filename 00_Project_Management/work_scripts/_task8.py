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
    """Move src to dst_dir. If dst exists, append _dup{counter} before extension (for files) or after name (for dirs)."""
    dst_dir.mkdir(parents=True, exist_ok=True)
    if src.is_file():
        stem = src.stem
        suffix = src.suffix
        dst = dst_dir / src.name
        if dst.exists():
            counter = 1
            while dst.exists():
                dst = dst_dir / f"{stem}_dup{counter}{suffix}"
                counter += 1
            out(f"  DUPLICATE, renamed to: {repr(dst.name)}")
    else:
        dst = dst_dir / src.name
        if dst.exists():
            counter = 1
            while dst.exists():
                dst = dst_dir / f"{src.name}_dup{counter}"
                counter += 1
            out(f"  DUPLICATE, renamed to: {repr(dst.name)}")
    try:
        shutil.move(str(src), str(dst))
        return True, str(dst), None
    except Exception as e:
        return False, None, str(e)

def dir_stats(path):
    """Return (recursive_file_count, total_size_bytes, first_5_children_reprs)"""
    file_count = 0
    total_size = 0
    first5 = []
    try:
        for item in path.rglob("*"):
            if item.is_file():
                file_count += 1
                try:
                    total_size += item.stat().st_size
                except Exception:
                    pass
    except Exception:
        pass
    try:
        children = sorted(path.iterdir(), key=lambda x: x.name)
        for c in children[:5]:
            tag = "[DIR]" if c.is_dir() else "[FILE]"
            try:
                sz = c.stat().st_size if c.is_file() else 0
                first5.append(f"{tag} {repr(c.name)} | {sz} bytes")
            except Exception:
                first5.append(f"{tag} {repr(c.name)} | ? bytes")
    except Exception:
        pass
    return file_count, total_size, first5

# ================================================================
# PART A: INVENTORY OF 08_AGENT_WORKSPACE
# ================================================================
out_rule()
out("PART A: INVENTORY OF 08_AGENT_WORKSPACE")
out_rule()

agent_ws = ROOT / "08_AGENT_WORKSPACE"
agent_items = []

if agent_ws.exists() and agent_ws.is_dir():
    for item in sorted(agent_ws.iterdir(), key=lambda x: x.name):
        tag = "[DIR]" if item.is_dir() else "[FILE]"
        try:
            sz = item.stat().st_size if item.is_file() else 0
        except Exception:
            sz = 0
        agent_items.append((tag, item.name, sz, item.is_dir()))
        out(f"  {tag} {repr(item.name)} | {sz} bytes")
        if item.is_dir():
            fcount, fsize, first5 = dir_stats(item)
            out(f"    recursive_file_count: {fcount}")
            out(f"    total_recursive_size_bytes: {fsize}")
            out(f"    first_5_children:")
            for fc in first5:
                out(f"      {fc}")
else:
    out("  08_AGENT_WORKSPACE does not exist")
# ================================================================
# PART B: CLASSIFY AND MOVE 08_AGENT_WORKSPACE CONTENTS
# ================================================================
out_rule()
out("PART B: CLASSIFY AND MOVE 08_AGENT_WORKSPACE CONTENTS")
out_rule()

# Create target folders
target_archive = ROOT / "00_Project_Management" / "Registers" / "agent_workspace_archive"
target_extracted = ROOT / "02_Text_and_Witnesses" / "extracted_texts"
target_sources = ROOT / "03_Sources_and_References"
target_methodology = ROOT / "04_Methodology_and_Analysis"

for d in [target_archive, target_extracted, target_sources, target_methodology]:
    try:
        d.mkdir(parents=True, exist_ok=True)
        out(f"  OK: created/verified {repr(str(d))}")
    except Exception as e:
        out(f"  ERROR creating {repr(str(d))}: {e}")

# Re-scan items at top level (may have changed since Part A)
agent_items_now = []
if agent_ws.exists() and agent_ws.is_dir():
    for item in sorted(agent_ws.iterdir(), key=lambda x: x.name):
        agent_items_now.append(item)

# Track additions to REASON.txt
reason_additions = []

def classify_agent(name):
    n = name.lower()
    # R1
    if n == 'extracted_content':
        return ('R1', target_extracted)
    # R2
    if n == 'thesis_latex_template':
        dst = target_methodology / "thesis_latex_template"
        return ('R2', dst)
    # R3
    if (n.startswith('_audit_') or n.startswith('_folder_') or
        n.startswith('_extraction_') or n.startswith('_script_')):
        return ('R3', target_archive)
    # R4
    if n == 'agent_workspace_index.md' or n.startswith('agent_'):
        return ('R4', ROOT / "00_Project_Management")
    # R5
    if n == 'agent_config.json':
        return ('R5', ROOT / "00_Project_Management")
    # R6
    if n.startswith('books_ali') or n.startswith('citations_references'):
        return ('R6', target_sources)
    # R7
    return ('R7_UNCLASSIFIED', None)

moved_count = 0
unclassified_agent = []

out(f"\n--- Classifying {len(agent_items_now)} items ---")
for item in agent_items_now:
    fname = item.name
    rule, dst_dir = classify_agent(fname)
    out(f"\n  {repr(fname)} -> {rule}")
    if dst_dir is None:
        unclassified_agent.append(item)
        out(f"    UNCLASSIFIED -> 98_Unclassified")
    else:
        ok, dst_path, err = move_with_dup(item, dst_dir)
        if ok:
            out(f"    MOVED to {repr(str(dst_dir))}")
            moved_count += 1
        else:
            out(f"    ERROR: {err}")
            unclassified_agent.append(item)

out(f"\n--- Classification summary ---")
out(f"  Total items processed: {len(agent_items_now)}")
out(f"  Moved: {moved_count}")
out(f"  Unclassified: {len(unclassified_agent)}")

# ================================================================
# PART C: PREVIEW 98_Unclassified (READ ONLY, no moves)
# ================================================================
out_rule()
out("PART C: PREVIEW 98_Unclassified (READ ONLY)")
out_rule()

unclass_dir = ROOT / "98_Unclassified"
unclass_files = []

if unclass_dir.exists() and unclass_dir.is_dir():
    for item in sorted(unclass_dir.iterdir(), key=lambda x: x.name):
        if item.is_file():
            try:
                sz = item.stat().st_size
            except Exception:
                sz = 0
            unclass_files.append((item.name, sz))
            out(f"  [FILE] {repr(item.name)} | {sz} bytes")
else:
    out("  98_Unclassified does not exist")

# Group counts
g_prefix = sum(1 for n, s in unclass_files if n[0] in ('G0','G1','G2','G3','G4','G5'))
exec_prefix = sum(1 for n, s in unclass_files if n.upper().startswith(('EXEC','EXECUTION','EXEC_SUMMARY')))
report_keywords = sum(1 for n, s in unclass_files if any(k in n.upper() for k in ('REPORT','REVIEW','AUDIT','SUMMARY')))
underscore_prefix = sum(1 for n, s in unclass_files if n.startswith('_'))
anything_else = len(unclass_files) - g_prefix - exec_prefix - report_keywords - underscore_prefix

out(f"\n--- Group counts ---")
out(f"  Starts with G0-G5: {g_prefix}")
out(f"  Starts with EXEC/EXECUTION/EXEC_SUMMARY: {exec_prefix}")
out(f"  Contains REPORT/REVIEW/AUDIT/SUMMARY: {report_keywords}")
out(f"  Starts with '_' (internal): {underscore_prefix}")
out(f"  Anything else: {anything_else}")

# Print REASON.txt content
out(f"\n--- REASON.txt content ---")
reason_path = unclass_dir / "REASON.txt"
if reason_path.exists():
    try:
        with open(reason_path, 'r', encoding='utf-8') as rf:
            print(rf.read())
    except Exception as e:
        out(f"  ERROR reading REASON.txt: {e}")
else:
    out("  REASON.txt does not exist")

# ================================================================
# PART D: VERIFY
# ================================================================
out_rule()
out("PART D: VERIFY")
out_rule()

# 1. List remaining items in 08_AGENT_WORKSPACE
out(f"\n--- 1. Remaining items in 08_AGENT_WORKSPACE ---")
remaining_agent = []
if agent_ws.exists() and agent_ws.is_dir():
    for item in sorted(agent_ws.iterdir(), key=lambda x: x.name):
        remaining_agent.append(item.name)
out(f"  Count: {len(remaining_agent)}")
for name in remaining_agent:
    out(f"    {repr(name)}")

if len(remaining_agent) == 0:
    archive_agent_shell = ROOT / "90_Archive" / "08_AGENT_WORKSPACE_SHELL"
    out(f"\n  08_AGENT_WORKSPACE is empty. Moving shell to archive:")
    out(f"    src: {repr(str(agent_ws))}")
    out(f"    dst: {repr(str(archive_agent_shell))}")
    if archive_agent_shell.exists():
        out(f"    SKIP: destination already exists: {repr(archive_agent_shell.name)}")
    else:
        try:
            shutil.move(str(agent_ws), str(archive_agent_shell))
            out(f"    OK: moved empty shell to {repr(str(archive_agent_shell))}")
        except Exception as e:
            out(f"    ERROR moving shell: {e}")
else:
    out(f"\n  08_AGENT_WORKSPACE does not exist or not accessible")

# 2. Print counts in target folders
out(f"\n--- 2. File counts in target folders ---")

def count_files_in_dir(dpath):
    if not dpath.exists() or not dpath.is_dir():
        return 0
    return len([f for f in dpath.iterdir() if f.is_file()])

target_counts_d = {
    "00_Project_Management\\Registers\\agent_workspace_archive": target_archive,
    "02_Text_and_Witnesses\\extracted_texts": target_extracted,
    "03_Sources_and_References": target_sources,
    "04_Methodology_and_Analysis": target_methodology,
    "98_Unclassified": unclass_dir,
}

for label, dpath in target_counts_d.items():
    cnt = count_files_in_dir(dpath)
    out(f"  {label}: {cnt} file(s)")

# 3. Save output to file
out_rule()
out("SAVE OUTPUT TO FILE")
out_rule()

mgmt_dir = ROOT / "00_Project_Management"
outfile = mgmt_dir / "_task8_log.txt"
full_output = "\n".join(lines)
try:
    with open(outfile, 'w', encoding='utf-8-sig') as f:
        f.write(full_output)
    fsize = outfile.stat().st_size
    out(f"OUTPUT WRITTEN TO: {repr(str(outfile))}")
    out(f"OUTPUT FILE SIZE: {fsize} bytes ({fsize / (1024*1024):.4f} MB)")
except Exception as e:
    out(f"ERROR writing output file: {e}")