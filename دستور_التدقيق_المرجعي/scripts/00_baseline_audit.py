#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Non-destructive baseline inventory for the doctoral-research repository.

This script inventories files and every visible/hidden worksheet in Excel
workbooks. It reports facts for review; it NEVER selects an authoritative
thesis/database file and NEVER edits source files.

Usage:
  python scripts/00_baseline_audit.py --root /path/to/DR
  python scripts/00_baseline_audit.py --root /path/to/DR --output BASELINE_AUDIT.json
  python scripts/00_baseline_audit.py --root /path/to/DR --include 02_Text_and_Witnesses/*.xlsx

Dependencies: Python 3.10+, openpyxl. python-docx is optional for DOCX structure counts.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

try:
    from openpyxl import load_workbook
except ImportError as exc:  # fail clearly; do not silently skip workbooks
    print("ERROR: openpyxl is required. Install with: pip install openpyxl", file=sys.stderr)
    raise SystemExit(2) from exc

OPTIONAL_DOCX = None
try:
    from docx import Document as _Document
    OPTIONAL_DOCX = _Document
except Exception:
    pass

DEFAULT_EXCLUDES = {
    ".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache",
    ".mypy_cache", "dist", "build", "vendor", "coverage", ".next", "target",
}
INCLUDE_EXTENSIONS = {
    ".xlsx", ".xlsm", ".csv", ".tsv", ".docx", ".docm", ".pdf",
    ".json", ".md", ".txt", ".yaml", ".yml", ".xml", ".py", ".js",
    ".mjs", ".jsonl", ".sql", ".toml", ".ini", ".cfg",
}
ID_HEADER_HINTS = {
    "evidence_id", "evd_id", "id", "معرف الشاهد", "معرف الدليل", "المعرف",
    "معرف", "رقم الشاهد",
}
TEXT_HEADER_HINTS = {
    "text", "original_text", "witness_text", "poem_text", "الشاهد", "النص",
    "نص الشاهد", "البيت", "الأبيات", "النص الشعري",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while True:
            block = handle.read(chunk_size)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def safe_rel(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except Exception:
        return str(path)


def header_key(value: Any) -> str:
    if value is None:
        return ""
    value = unicodedata.normalize("NFKC", str(value)).strip().lower()
    value = re.sub(r"[\s\-/]+", "_", value)
    return value


def normalize_arabic_candidate(value: Any) -> str:
    """Candidate-matching normalization only; never replaces original text."""
    if value is None:
        return ""
    text = unicodedata.normalize("NFC", str(value))
    text = re.sub(r"[\u064B-\u065F\u0670]", "", text)  # diacritics
    text = text.replace("ـ", "")  # tatweel
    text = text.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ٱ", "ا")
    text = text.replace("ى", "ي")
    text = re.sub(r"[\s\u00A0]+", " ", text).strip()
    return text


def profile_values(values: list[Any]) -> dict[str, Any]:
    nonblank = [v for v in values if v is not None and str(v).strip() != ""]
    string_values = [str(v).strip() for v in nonblank]
    counts = Counter(string_values)
    duplicate_values = {k: n for k, n in counts.items() if n > 1}
    return {
        "nonblank_values": len(nonblank),
        "blank_or_null_values": len(values) - len(nonblank),
        "unique_nonblank_values": len(counts),
        "duplicate_rows_beyond_first": sum(n - 1 for n in duplicate_values.values()),
        "duplicate_value_groups": len(duplicate_values),
        "duplicate_examples": [
            {"value": k[:180], "count": n}
            for k, n in sorted(duplicate_values.items(), key=lambda item: (-item[1], item[0]))[:20]
        ],
    }


def workbook_profile(path: Path, root: Path) -> dict[str, Any]:
    result: dict[str, Any] = {"path": safe_rel(path, root), "type": "excel_workbook", "sheets": []}
    keep_vba = path.suffix.lower() == ".xlsm"
    wb = load_workbook(path, read_only=False, data_only=False, keep_vba=keep_vba)
    try:
        for ws in wb.worksheets:  # includes hidden and veryHidden sheets
            max_row = ws.max_row or 0
            max_col = ws.max_column or 0
            first_data_row = None
            for row in ws.iter_rows(min_row=1, max_row=min(max_row, 30), values_only=True):
                if any(v is not None and str(v).strip() for v in row):
                    first_data_row = list(row)
                    break
            if first_data_row is None:
                result["sheets"].append({
                    "sheet_name": ws.title, "sheet_state": ws.sheet_state,
                    "max_row_dimension": max_row, "max_column_dimension": max_col,
                    "nonempty_data_rows": 0, "header_row_index": None,
                    "candidate_id_columns": [], "candidate_text_columns": [],
                    "formula_cells": 0,
                })
                continue

            header_row_idx = 1
            # Identify the first non-empty row as a candidate header; record this assumption.
            for idx in range(1, min(max_row, 30) + 1):
                vals = [c.value for c in ws[idx]]
                if any(v is not None and str(v).strip() for v in vals):
                    header_row_idx = idx
                    headers = vals
                    break
            else:
                headers = first_data_row

            candidate_ids = []
            candidate_texts = []
            for col_idx, header in enumerate(headers, start=1):
                hk = header_key(header)
                if hk in ID_HEADER_HINTS or hk.endswith("_evidence_id") or hk.endswith("_evd_id"):
                    candidate_ids.append((col_idx, str(header)))
                if hk in TEXT_HEADER_HINTS or any(token in hk for token in ("witness_text", "poem_text", "نص_الشاهد")):
                    candidate_texts.append((col_idx, str(header)))

            col_profiles = []
            for col_idx, header in candidate_ids + candidate_texts:
                values = [ws.cell(row=r, column=col_idx).value for r in range(header_row_idx + 1, max_row + 1)]
                col_profiles.append({
                    "column_index": col_idx,
                    "header": header,
                    "role": "id" if (col_idx, header) in candidate_ids else "text",
                    **profile_values(values),
                })

            nonempty_rows = 0
            formula_cells = 0
            for row in ws.iter_rows(min_row=header_row_idx + 1, max_row=max_row, values_only=False):
                if any(cell.value is not None and str(cell.value).strip() for cell in row):
                    nonempty_rows += 1
                formula_cells += sum(1 for cell in row if isinstance(cell.value, str) and cell.value.startswith("="))

            result["sheets"].append({
                "sheet_name": ws.title,
                "sheet_state": ws.sheet_state,
                "max_row_dimension": max_row,
                "max_column_dimension": max_col,
                "nonempty_data_rows": nonempty_rows,
                "header_row_index_assumed": header_row_idx,
                "candidate_id_columns": [h for _, h in candidate_ids],
                "candidate_text_columns": [h for _, h in candidate_texts],
                "candidate_column_profiles": col_profiles,
                "formula_cells": formula_cells,
                "warning": "Header row is a heuristic; verify manually before adopting counts." if candidate_ids or candidate_texts else "No recognizable ID/text columns were detected automatically.",
            })
    finally:
        wb.close()
    result["sheet_count"] = len(result["sheets"])
    result["hidden_sheet_count"] = sum(1 for s in result["sheets"] if s["sheet_state"] != "visible")
    result["total_nonempty_data_rows"] = sum(s["nonempty_data_rows"] for s in result["sheets"])
    return result


def csv_profile(path: Path, root: Path) -> dict[str, Any]:
    delimiter = "\t" if path.suffix.lower() == ".tsv" else ","
    rows = 0
    header = None
    with path.open("r", encoding="utf-8-sig", newline="", errors="replace") as handle:
        reader = csv.reader(handle, delimiter=delimiter)
        for row in reader:
            if header is None:
                header = row
            elif any(str(v).strip() for v in row):
                rows += 1
    return {"path": safe_rel(path, root), "type": "delimited_text", "delimiter": "TAB" if delimiter == "\t" else "COMMA", "header_candidate": header, "data_rows_nonempty": rows}


def docx_profile(path: Path, root: Path) -> dict[str, Any]:
    result = {"path": safe_rel(path, root), "type": "word_document", "structure_status": "hash_only_python_docx_unavailable"}
    if OPTIONAL_DOCX:
        doc = OPTIONAL_DOCX(path)
        result.update({
            "structure_status": "readable_by_python_docx",
            "paragraph_count": len(doc.paragraphs),
            "table_count": len(doc.tables),
            "section_count": len(doc.sections),
            "nonempty_paragraphs": sum(1 for p in doc.paragraphs if p.text.strip()),
        })
    return result


def inventory_file(path: Path, root: Path) -> dict[str, Any]:
    stat = path.stat()
    record: dict[str, Any] = {
        "path": safe_rel(path, root),
        "suffix": path.suffix.lower(),
        "size_bytes": stat.st_size,
        "modified_at_utc": datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "sha256": sha256_file(path),
    }
    suffix = path.suffix.lower()
    if suffix in {".xlsx", ".xlsm"}:
        record["profile"] = workbook_profile(path, root)
    elif suffix in {".csv", ".tsv"}:
        record["profile"] = csv_profile(path, root)
    elif suffix in {".docx", ".docm"}:
        record["profile"] = docx_profile(path, root)
    elif suffix == ".json":
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            record["json_profile"] = {"parseable": True, "top_level_type": type(data).__name__, "top_level_keys": list(data)[:100] if isinstance(data, dict) else None, "top_level_count": len(data) if isinstance(data, (dict, list)) else None}
        except Exception as exc:
            record["json_profile"] = {"parseable": False, "error": str(exc)[:300]}
    return record


def iter_files(root: Path, includes: list[str] | None) -> Iterable[Path]:
    if includes:
        for pattern in includes:
            yield from sorted(root.glob(pattern))
        return
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        try:
            relative_parts = path.relative_to(root).parts
        except ValueError:
            continue
        if any(part in DEFAULT_EXCLUDES for part in relative_parts):
            continue
        if path.suffix.lower() in INCLUDE_EXTENSIONS:
            yield path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, help="Project/repository root directory")
    parser.add_argument("--output", default="BASELINE_AUDIT.json", help="Output JSON path (default: BASELINE_AUDIT.json)")
    parser.add_argument("--include", action="append", help="Optional glob relative to root; repeatable. If supplied, only matched files are inventoried.")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        parser.error(f"Root is not a directory: {root}")

    output = Path(args.output).expanduser()
    if not output.is_absolute():
        output = (Path.cwd() / output).resolve()
    manifest_csv = output.with_name("FILES_MANIFEST.csv")
    generated_paths = {output.resolve(), manifest_csv.resolve()}
    paths = sorted(set(
        p.resolve() for p in iter_files(root, args.include)
        if p.is_file() and p.resolve() not in generated_paths
    ))
    records = []
    failures = []
    for path in paths:
        try:
            records.append(inventory_file(path, root))
        except Exception as exc:
            failures.append({"path": safe_rel(path, root), "error_type": type(exc).__name__, "error": str(exc)[:500]})

    by_suffix = Counter(r["suffix"] or "[no extension]" for r in records)
    report = {
        "report_type": "NON_DESTRUCTIVE_BASELINE_INVENTORY",
        "schema_version": "1.0.0",
        "generated_at_utc": utc_now(),
        "root": str(root),
        "file_count_scanned": len(records),
        "scan_failures_count": len(failures),
        "files_by_extension": dict(sorted(by_suffix.items())),
        "files": records,
        "scan_failures": failures,
        "baseline_decision": {
            "status": "UNADOPTED_REQUIRES_RESEARCHER_DECISION",
            "authoritative_thesis_version": None,
            "authoritative_evidence_database": None,
            "authoritative_reference_register": None,
            "note": "This program inventories and profiles files only. It does not designate an authoritative source, reconcile records, judge attribution, verify quotations, or approve a baseline.",
        },
        "method_limits": [
            "Excel header detection is heuristic; verify the header row and intended table range manually.",
            "All worksheets, including hidden worksheets, are reported separately.",
            "Formula cells are counted; formula results may differ from cached values and require workbook-level review.",
            "Text normalization is not used to overwrite source text or to prove duplicate identity.",
            "A matching digest proves byte identity only, not scholarly authority or correctness.",
            "PDFs are hashed and inventoried but not OCRed or text-verified by this script.",
        ],
    }

    output.parent.mkdir(parents=True, exist_ok=True)
    with manifest_csv.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["path", "suffix", "size_bytes", "modified_at_utc", "sha256", "profile_type"])
        writer.writeheader()
        for rec in records:
            writer.writerow({
                "path": rec.get("path"),
                "suffix": rec.get("suffix"),
                "size_bytes": rec.get("size_bytes"),
                "modified_at_utc": rec.get("modified_at_utc"),
                "sha256": rec.get("sha256"),
                "profile_type": (rec.get("profile") or {}).get("type", rec.get("type", "file")),
            })
    report["files_manifest_csv"] = str(manifest_csv)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"BASELINE inventory written: {output}")
    print(f"FILES manifest written: {manifest_csv}")
    print(f"Files profiled: {len(records)} | failures: {len(failures)}")
    for ext, count in sorted(by_suffix.items()):
        print(f"  {ext}: {count}")
    print("STATUS: UNADOPTED — researcher must select authoritative versions and approve B0 in AUDIT_LOG.")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
