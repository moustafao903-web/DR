import os, sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

ROOT = Path(r"F:\DR")
lines = []

def out(text=""):
    lines.append(str(text))
    print(text)

def out_rule(char="="):
    out(char * 70)

def recursive_children_count(path):
    count = 0
    try:
        for _ in path.rglob("*"):
            count += 1
    except Exception:
        pass
    return count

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

def ext_category(suffix):
    s = suffix.lower()
    if s in ('.docx', '.pdf', '.json', '.csv', '.xlsx', '.py', '.md'):
        return s
    return 'other'

def count_extensions(path):
    counts = {'.docx': 0, '.pdf': 0, '.json': 0, '.csv': 0,
              '.xlsx': 0, '.py': 0, '.md': 0, 'other': 0}
    try:
        for f in path.rglob("*"):
            if f.is_file():
                counts[ext_category(f.suffix)] += 1
    except Exception:
        pass
    return counts

def top_largest_files(path, n):
    files = []
    try:
        for f in path.rglob("*"):
            if f.is_file():
                try:
                    files.append((f.stat().st_size, str(f)))
                except Exception:
                    pass
    except Exception:
        pass
    files.sort(key=lambda x: x[0], reverse=True)
    return files[:n]

def subfolders_with_own_subfolders(path):
    result = []
    try:
        for child in path.iterdir():
            if child.is_dir():
                has_sub = False
                try:
                    for grand in child.iterdir():
                        if grand.is_dir():
                            has_sub = True
                            break
                except Exception:
                    pass
                if has_sub:
                    sz = total_recursive_size(child)
                    result.append((child.name, sz))
    except Exception:
        pass
    return result

# ================================================================
# PART A: 6 MISSING FOLDERS
# ================================================================
out_rule()
out("PART A: DETAIL FOR 6 MISSING FOLDERS")
out_rule()

folder_a_list = [
    "02_WORKING_ACTIVE",
    "08_AGENT_WORKSPACE",
    "WORKSPACE_REORGANIZATION_BACKUP",
    "WORKSPACE_REORGANIZATION_STAGE_A",
    "WORKSPACE_REORGANIZATION_STAGE_B",
    "WORKSPACE_REORGANIZATION_STAGE_C",
]

folder_a_summary = []

for fname in folder_a_list:
    p = ROOT / fname
    out(f"\n{'-'*60}")
    out(f"Folder: {repr(fname)}")
    out(f"Full path: {repr(str(p))}")
    out(f"exists: {p.exists()}, is_dir: {p.is_dir()}")
    if not p.exists() or not p.is_dir():
        out("NOT FOUND - skipping detail")
        folder_a_summary.append((fname, 0, 0.0, False, False))
        continue

    child_count = recursive_children_count(p)
    total_size = total_recursive_size(p)
    total_size_mb = total_size / (1024 * 1024)
    out(f"recursive_children_count: {child_count}")
    out(f"total_recursive_size_bytes: {total_size}")
    out(f"total_recursive_size_MB: {total_size_mb:.4f}")

    try:
        children = sorted(p.iterdir(), key=lambda x: x.name)
        out(f"top_level_children_count: {len(children)}")
        out("first_20_top_level_children:")
        for c in children[:20]:
            tag = "[DIR]" if c.is_dir() else "[FILE]"
            try:
                sz = c.stat().st_size if c.is_file() else 0
                out(f"  {tag} {repr(c.name)} | {sz} bytes")
            except Exception as e:
                out(f"  {tag} {repr(c.name)} | ERROR: {e}")
    except Exception as e:
        out(f"ERROR reading top-level children: {e}")

    sub_with_sub = subfolders_with_own_subfolders(p)
    out(f"subfolders_with_own_subfolders_count: {len(sub_with_sub)}")
    for sname, ssize in sub_with_sub:
        out(f"  SUBFOLDER_HAS_SUB: {repr(sname)} | recursive_size_bytes: {ssize}")

    ext_counts = count_extensions(p)
    out(f"extension_counts: {ext_counts}")

    largest = top_largest_files(p, 10)
    out("top_10_largest_files:")
    for sz, fpath in largest:
        mb = sz / (1024 * 1024)
        out(f"  {sz} bytes ({mb:.4f} MB) | {repr(fpath)}")

    has_thesis_docx = False
    has_json_db = False
    try:
        for f in p.rglob("*"):
            if f.is_file():
                if f.suffix.lower() == '.docx':
                    has_thesis_docx = True
                if f.suffix.lower() == '.json':
                    has_json_db = True
    except Exception:
        pass
    out(f"has_thesis_docx: {has_thesis_docx}")
    out(f"has_json_db: {has_json_db}")

    folder_a_summary.append((fname, child_count, total_size_mb, has_thesis_docx, has_json_db))

# ================================================================
# PART B: DEEP INSPECTION OF 99_Old_Archive_TEMP
# ================================================================
out_rule()
out("PART B: DEEP INSPECTION OF 99_Old_Archive_TEMP")
out_rule()

p_b = ROOT / "99_Old_Archive_TEMP"
out(f"exists: {p_b.exists()}, is_dir: {p_b.is_dir()}")
if p_b.exists() and p_b.is_dir():
    try:
        children_b = sorted(p_b.iterdir(), key=lambda x: x.name)
        out(f"immediate_children_count: {len(children_b)}")
        out("immediate_children_names_first_40:")
        for c in children_b[:40]:
            tag = "[DIR]" if c.is_dir() else "[FILE]"
            out(f"  {tag} {repr(c.name)}")
    except Exception as e:
        out(f"ERROR reading immediate children: {e}")

    ext_counts_b = count_extensions(p_b)
    out(f"file_counts_by_extension_recursive: {ext_counts_b}")
    total_docs_b = sum(v for k, v in ext_counts_b.items() if k != 'other')
    out(f"total_doc_ext_files: {total_docs_b}")

    largest_b = top_largest_files(p_b, 15)
    out("top_15_largest_files:")
    for sz, fpath in largest_b:
        mb = sz / (1024 * 1024)
        out(f"  {sz} bytes ({mb:.4f} MB) | {repr(fpath)}")

    found_thesis_folder = []
    try:
        for d in p_b.rglob("*"):
            if d.is_dir() and d.name == "05_DOCX_THESIS":
                found_thesis_folder.append(str(d))
    except Exception as e:
        out(f"ERROR searching for 05_DOCX_THESIS folder: {e}")
    out(f"contains_folder_named_05_DOCX_THESIS: {len(found_thesis_folder) > 0}")
    for fp in found_thesis_folder:
        out(f"  FOUND: {repr(fp)}")

    arabic_prefixes = [
        "01_التمهيد", "02_الفصل", "03_الفصل", "04_الفصل",
        "05_الفصل", "06_الفصل", "07_الفصل", "08_الفصل",
    ]
    found_arabic_files = []
    try:
        for f in p_b.rglob("*"):
            if f.is_file():
                for pre in arabic_prefixes:
                    if f.name.startswith(pre):
                        found_arabic_files.append((f.name, str(f), f.stat().st_size))
                        break
    except Exception as e:
        out(f"ERROR searching arabic prefixed files: {e}")
    out(f"files_matching_01_التمهيد_through_08_الفصل_count: {len(found_arabic_files)}")
    for name, fpath, sz in found_arabic_files:
        mb = sz / (1024 * 1024)
        out(f"  {repr(name)} | {sz} bytes ({mb:.4f} MB) | {repr(fpath)}")

    specific_json = ["master_data.json", "witness_search_results.json",
                     "all_thesis_text.json", "chapter_texts.json"]
    out("specific_json_files_check:")
    for jname in specific_json:
        found_paths = []
        try:
            for f in p_b.rglob(jname):
                if f.is_file():
                    found_paths.append((str(f), f.stat().st_size))
        except Exception as e:
            out(f"  ERROR searching {jname}: {e}")
        if found_paths:
            for fp, sz in found_paths:
                mb = sz / (1024 * 1024)
                out(f"  {jname}: FOUND | {sz} bytes ({mb:.4f} MB) | {repr(fp)}")
        else:
            out(f"  {jname}: NOT FOUND")

    child_count_b = recursive_children_count(p_b)
    total_size_b = total_recursive_size(p_b)
    total_size_b_mb = total_size_b / (1024 * 1024)
    has_thesis_docx_b = any(f.suffix.lower() == '.docx' for f in p_b.rglob("*") if f.is_file())
    has_json_db_b = any(f.suffix.lower() == '.json' for f in p_b.rglob("*") if f.is_file())
    out(f"\nPART_B_SUMMARY: 99_Old_Archive_TEMP | children={child_count_b} | size_MB={total_size_b_mb:.4f} | has_thesis_docx={has_thesis_docx_b} | has_json_db={has_json_db_b}")
else:
    out("99_Old_Archive_TEMP NOT FOUND")

# ================================================================
# PART C: DEEP INSPECTION OF 04_DATA_REGISTERS
# ================================================================
out_rule()
out("PART C: DEEP INSPECTION OF 04_DATA_REGISTERS")
out_rule()

p_c = ROOT / "04_DATA_REGISTERS"
out(f"exists: {p_c.exists()}, is_dir: {p_c.is_dir()}")
if p_c.exists() and p_c.is_dir():
    try:
        children_c = sorted(p_c.iterdir(), key=lambda x: x.name)
        out(f"immediate_children_count: {len(children_c)}")
        out("immediate_children_names_first_40:")
        for c in children_c[:40]:
            tag = "[DIR]" if c.is_dir() else "[FILE]"
            out(f"  {tag} {repr(c.name)}")
    except Exception as e:
        out(f"ERROR reading immediate children: {e}")

    ext_counts_c = count_extensions(p_c)
    out(f"file_counts_by_extension_recursive: {ext_counts_c}")

    specific_json_c = ["master_data.json", "master_summary.json",
                       "witness_search_results.json", "chapter_texts.json",
                       "all_thesis_text.json"]
    out("specific_json_files_check:")
    for jname in specific_json_c:
        found_paths = []
        try:
            for f in p_c.rglob(jname):
                if f.is_file():
                    found_paths.append((str(f), f.stat().st_size))
        except Exception as e:
            out(f"  ERROR searching {jname}: {e}")
        if found_paths:
            for fp, sz in found_paths:
                mb = sz / (1024 * 1024)
                out(f"  {jname}: FOUND | {sz} bytes ({mb:.4f} MB) | {repr(fp)}")
        else:
            out(f"  {jname}: NOT FOUND")

    root_file_names = set()
    try:
        for item in ROOT.iterdir():
            if item.is_file():
                root_file_names.add(item.name)
    except Exception:
        pass

    unique_xlsx_csv_json = []
    try:
        for f in p_c.rglob("*"):
            if f.is_file() and f.suffix.lower() in ('.xlsx', '.csv', '.json'):
                if f.name not in root_file_names:
                    unique_xlsx_csv_json.append((f.name, str(f), f.stat().st_size))
    except Exception as e:
        out(f"ERROR checking unique extensions: {e}")
    out(f".xlsx/.csv/.json files NOT at root level: count={len(unique_xlsx_csv_json)}")
    for name, fpath, sz in unique_xlsx_csv_json[:20]:
        mb = sz / (1024 * 1024)
        out(f"  {repr(name)} | {sz} bytes ({mb:.4f} MB) | {repr(fpath)}")
    if len(unique_xlsx_csv_json) > 20:
        out(f"  ... and {len(unique_xlsx_csv_json) - 20} more")

    child_count_c = recursive_children_count(p_c)
    total_size_c = total_recursive_size(p_c)
    total_size_c_mb = total_size_c / (1024 * 1024)
    has_thesis_docx_c = any(f.suffix.lower() == '.docx' for f in p_c.rglob("*") if f.is_file())
    has_json_db_c = any(f.suffix.lower() == '.json' for f in p_c.rglob("*") if f.is_file())
    out(f"\nPART_C_SUMMARY: 04_DATA_REGISTERS | children={child_count_c} | size_MB={total_size_c_mb:.4f} | has_thesis_docx={has_thesis_docx_c} | has_json_db={has_json_db_c}")
else:
    out("04_DATA_REGISTERS NOT FOUND")
    child_count_c = 0
    total_size_c_mb = 0.0
    has_thesis_docx_c = False
    has_json_db_c = False

# ================================================================
# PART D: SAVE OUTPUT TO FILE
# ================================================================
out_rule()
out("PART D: SAVE OUTPUT TO FILE")
out_rule()

mgmt_dir = ROOT / "00_Project_Management"
out(f"00_Project_Management exists: {mgmt_dir.exists()}, is_dir: {mgmt_dir.is_dir()}")
outfile = mgmt_dir / "_task4b_inspection.txt"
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
# PART E: SUMMARY FOR HUMAN
# ================================================================
out_rule()
out("PART E: SUMMARY FOR HUMAN")
out_rule()

out(f"Total folders inspected: 8")
out("")
out("6 missing folders (Part A):")
for fname, child_count, size_mb, has_docx, has_json in folder_a_summary:
    out(f"  {fname} | children={child_count} | size_MB={size_mb:.4f} | has_thesis_docx={'yes' if has_docx else 'no'} | has_json_db={'yes' if has_json else 'no'}")

child_count_b = recursive_children_count(p_b) if (p_b.exists() and p_b.is_dir()) else 0
total_size_b = total_recursive_size(p_b) if (p_b.exists() and p_b.is_dir()) else 0
total_size_b_mb = total_size_b / (1024 * 1024)
has_thesis_docx_b = any(f.suffix.lower() == '.docx' for f in p_b.rglob("*") if f.is_file()) if (p_b.exists() and p_b.is_dir()) else False
has_json_db_b = any(f.suffix.lower() == '.json' for f in p_b.rglob("*") if f.is_file()) if (p_b.exists() and p_b.is_dir()) else False
out("")
out("99_Old_Archive_TEMP (Part B):")
out(f"  99_Old_Archive_TEMP | children={child_count_b} | size_MB={total_size_b_mb:.4f} | has_thesis_docx={'yes' if has_thesis_docx_b else 'no'} | has_json_db={'yes' if has_json_db_b else 'no'}")

out("")
out("04_DATA_REGISTERS (Part C):")
out(f"  04_DATA_REGISTERS | children={child_count_c} | size_MB={total_size_c_mb:.4f} | has_thesis_docx={'yes' if has_thesis_docx_c else 'no'} | has_json_db={'yes' if has_json_db_c else 'no'}")

out("")
out(f"Full detail saved to: {repr(str(outfile))}")
out(f"Output file size: {outfile.stat().st_size} bytes")