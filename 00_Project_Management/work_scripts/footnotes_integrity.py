"""
Comprehensive footnotes integrity analysis for F-001 (الخطة والاطروحه كامله.docx)
and F-002 (MASTER_THESIS_COMPLETE_DRAFT.docx)
"""
import zipfile
from lxml import etree as ET
from collections import Counter
import re
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from pathlib import Path

out_dir = Path(r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\01_OUTPUTS")
XMLNS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": XMLNS}

def txt(el):
    return "".join(el.itertext()).strip()

def get_para_text(doc_tree):
    paras = []
    for p in doc_tree.xpath(".//w:p", namespaces=NS):
        paras.append(txt(p))
    return paras

def analyze_footnotes(docx_path, version_label):
    """Deep analysis of footnote integrity."""
    with zipfile.ZipFile(docx_path) as z:
        doc_tree = ET.fromstring(z.read("word/document.xml"))
        try:
            fn_tree = ET.fromstring(z.read("word/footnotes.xml"))
        except KeyError:
            fn_tree = None

    result = {"version": version_label, "path": str(docx_path)}

    # --- DOCUMENT BODY: footnote references ---
    all_refs = doc_tree.xpath(".//w:footnoteReference", namespaces=NS)
    del_refs = [r for r in all_refs if r.xpath("ancestor::w:del", namespaces=NS)]
    active_refs = [r for r in all_refs if not r.xpath("ancestor::w:del", namespaces=NS)]

    ref_ids_active = [r.get(f"{{{XMLNS}}}id") for r in active_refs]
    result["total_refs_in_doc"] = len(all_refs)
    result["deleted_refs"] = len(del_refs)
    result["active_refs"] = len(active_refs)
    result["ref_ids_active"] = ref_ids_active

    if fn_tree is None:
        result["total_fn_elements"] = 0
        result["regular_fns"] = {}
        result["missing_bodies"] = []
        result["uncalled_bodies"] = []
        result["dup_refs"] = {}
        return result

    # --- FOOTNOTES.XML: footnote bodies ---
    all_fns = fn_tree.xpath(".//w:footnote", namespaces=NS)
    fn_dict = {}
    for fn in all_fns:
        fn_id = fn.get(f"{{{XMLNS}}}id")
        fn_type = fn.get(f"{{{XMLNS}}}type")
        body = txt(fn)
        fn_dict[fn_id] = {"type": fn_type, "text": body}

    result["total_fn_elements"] = len(all_fns)
    result["fn_types"] = dict(Counter(fn["type"] for fn in fn_dict.values()))

    regular_fns = {k: v for k, v in fn_dict.items()
                   if v["type"] not in ["separator", "continuationSeparator"]}
    result["regular_fns"] = regular_fns

    active_ref_set = set(ref_ids_active)
    reg_fn_set = set(regular_fns.keys())

    missing = list(active_ref_set - reg_fn_set)
    uncalled = list(reg_fn_set - active_ref_set)

    result["missing_bodies"] = sorted(missing, key=lambda x: int(x) if x and x.lstrip("-").isdigit() else 99999)
    result["uncalled_bodies"] = sorted(uncalled, key=lambda x: int(x) if x and x.lstrip("-").isdigit() else 99999)

    # Duplicates
    ref_counts = Counter(ref_ids_active)
    result["dup_refs"] = {k: v for k, v in ref_counts.items() if v > 1}

    # Empty bodies
    empty_fns = [k for k, v in regular_fns.items() if not v["text"]]
    result["empty_bodies"] = empty_fns

    # Sequential check: are IDs sequential 1..N?
    numeric_ids = []
    for rid in ref_ids_active:
        try:
            numeric_ids.append(int(rid))
        except (TypeError, ValueError):
            pass
    numeric_ids.sort()
    expected = list(range(1, len(numeric_ids) + 1))
    if numeric_ids and max(numeric_ids) == len(numeric_ids):
        result["sequential"] = "نعم — متسلسلة 1 إلى N"
    else:
        gaps = sorted(set(expected) - set(numeric_ids))
        result["sequential"] = f"لا — ثغرات في: {gaps[:10]}{'...' if len(gaps) > 10 else ''}"
        result["seq_gaps"] = gaps

    return result

v1_path = r"F:\DR\01_Thesis\الخطة والاطروحه كامله.docx"
v2_path = r"F:\DR\01_Thesis\MASTER_THESIS_COMPLETE_DRAFT.docx"

r1 = analyze_footnotes(v1_path, "F-001 (الخطة والاطروحه كامله)")
r2 = analyze_footnotes(v2_path, "F-002 (MASTER_THESIS_COMPLETE_DRAFT)")

# Print summary
for r in [r1, r2]:
    print("=" * 60)
    print(f"VERSION: {r['version']}")
    print(f"  Active refs in body:         {r['active_refs']}")
    print(f"  Regular FN bodies:           {len(r.get('regular_fns', {}))}")
    print(f"  Refs without body:           {len(r.get('missing_bodies', []))}")
    print(f"  Bodies without ref:          {len(r.get('uncalled_bodies', []))}")
    print(f"  Duplicate refs:              {len(r.get('dup_refs', {}))}")
    print(f"  Empty FN bodies:             {len(r.get('empty_bodies', []))}")
    print(f"  Sequential numbering:        {r.get('sequential', 'N/A')}")

# ---- Build Excel output ----
wb = openpyxl.Workbook()
wb.remove(wb.active)

# ----- SHEET 1: SUMMARY -----
ws1 = wb.create_sheet("SUMMARY")
hdr_fill = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid")
hdr_font = Font(bold=True, color="FFFFFF", size=11)
ok_fill = PatternFill(start_color="D9EAD3", end_color="D9EAD3", fill_type="solid")
warn_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
err_fill = PatternFill(start_color="FFCDD2", end_color="FFCDD2", fill_type="solid")

headers = [
    "المؤشر",
    "F-001 (المرجعية)",
    "F-002 (البديلة)",
    "الحالة"
]
ws1.append(headers)
for c in ws1[1]:
    c.fill = hdr_fill
    c.font = hdr_font
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

r1_missing = len(r1.get("missing_bodies", []))
r1_uncalled = len(r1.get("uncalled_bodies", []))
r2_missing = len(r2.get("missing_bodies", []))
r2_uncalled = len(r2.get("uncalled_bodies", []))

rows = [
    ("إجمالي الإحالات الهامشية الفعّالة في المتن",
     r1["active_refs"], r2["active_refs"],
     "✅" if r1["active_refs"] > 0 else "⚠️"),
    ("إجمالي متون الحواشي (body)في footnotes.xml",
     len(r1.get("regular_fns", {})), len(r2.get("regular_fns", {})),
     "✅ F-001 مكتملة" if len(r1.get("regular_fns", {})) == r1["active_refs"] else "⚠️"),
    ("إحالات بلا متن حاشية (Missing Bodies)",
     r1_missing, r2_missing,
     "✅ صفر" if r1_missing == 0 else f"⚠️ {r1_missing} إحالة بلا متن"),
    ("متون بلا إحالة (Uncalled Bodies)",
     r1_uncalled, r2_uncalled,
     "✅ صفر" if r1_uncalled == 0 else f"⚠️ {r1_uncalled} متون فائضة"),
    ("إحالات مكررة (Duplicate Refs)",
     len(r1.get("dup_refs", {})), len(r2.get("dup_refs", {})),
     "✅" if not r1.get("dup_refs") else "⚠️"),
    ("متون حواشٍ فارغة (Empty Bodies)",
     len(r1.get("empty_bodies", [])), len(r2.get("empty_bodies", [])),
     "✅" if not r1.get("empty_bodies") else "⚠️"),
    ("تسلسل الترقيم",
     r1.get("sequential", "N/A"), r2.get("sequential", "N/A"),
     "✅" if "نعم" in str(r1.get("sequential", "")) else "⚠️"),
    ("إحالات محذوفة (w:del refs)",
     r1["deleted_refs"], r2["deleted_refs"],
     "✅ صفر" if r1["deleted_refs"] == 0 else "⚠️"),
]
for row in rows:
    ws1.append(list(row))
    r_idx = ws1.max_row
    status = str(row[3])
    fill = ok_fill if "✅" in status else (err_fill if "⚠️" in status and r2_missing > 100 else warn_fill)
    for c in ws1[r_idx]:
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

ws1.column_dimensions["A"].width = 38
ws1.column_dimensions["B"].width = 20
ws1.column_dimensions["C"].width = 20
ws1.column_dimensions["D"].width = 35

# ----- SHEET 2: FOOTNOTES_DETAIL_F001 -----
ws2 = wb.create_sheet("FOOTNOTES_F001_DETAIL")
ws2.append(["fn_id", "ref_called_in_body", "has_body", "body_text_first_200", "empty_body", "issues"])
for c in ws2[1]:
    c.fill = hdr_fill
    c.font = hdr_font
    c.alignment = Alignment(horizontal="center", vertical="center")

regular = r1.get("regular_fns", {})
active_set = set(r1["ref_ids_active"])
for fn_id in sorted(regular.keys(), key=lambda x: int(x) if x and x.lstrip("-").isdigit() else 99999):
    body_text = regular[fn_id]["text"]
    is_empty = not body_text.strip()
    is_called = fn_id in active_set
    issues = []
    if is_empty:
        issues.append("متن فارغ")
    if not is_called:
        issues.append("لا توجد إحالة من المتن")
    ws2.append([
        fn_id,
        "نعم" if is_called else "لا",
        "نعم",
        body_text[:200] if body_text else "",
        "نعم" if is_empty else "لا",
        "; ".join(issues) if issues else "سليمة"
    ])
    r_idx = ws2.max_row
    if issues:
        for c in ws2[r_idx]:
            c.fill = warn_fill

for col in ws2.columns:
    max_len = max(len(str(c.value or "")) for c in col)
    ws2.column_dimensions[get_column_letter(col[0].column)].width = min(max(max_len + 2, 10), 60)

# ----- SHEET 3: FOOTNOTES_DETAIL_F002 -----
ws3 = wb.create_sheet("FOOTNOTES_F002_DETAIL")
ws3.append(["fn_id", "ref_called_in_body", "has_body", "body_text_first_200", "empty_body", "issues"])
for c in ws3[1]:
    c.fill = hdr_fill
    c.font = hdr_font
    c.alignment = Alignment(horizontal="center", vertical="center")

regular2 = r2.get("regular_fns", {})
active_set2 = set(r2["ref_ids_active"])
# Also add refs in body but not in footnotes.xml
all_ids_to_show = set(r2["ref_ids_active"]) | set(regular2.keys())
for fn_id in sorted(all_ids_to_show, key=lambda x: int(x) if x and x.lstrip("-").isdigit() else 99999):
    has_body = fn_id in regular2
    body_text = regular2.get(fn_id, {}).get("text", "") if has_body else ""
    is_empty = not body_text.strip()
    is_called = fn_id in active_set2
    issues = []
    if not has_body:
        issues.append("❌ متن مفقود كلياً")
    elif is_empty:
        issues.append("متن فارغ")
    if not is_called:
        issues.append("لا توجد إحالة من المتن")
    ws3.append([
        fn_id,
        "نعم" if is_called else "لا",
        "نعم" if has_body else "لا",
        body_text[:200] if body_text else "",
        "نعم" if is_empty else ("لا" if has_body else "مفقود"),
        "; ".join(issues) if issues else "سليمة"
    ])
    r_idx = ws3.max_row
    if "❌" in " ".join(issues):
        for c in ws3[r_idx]:
            c.fill = err_fill
    elif issues:
        for c in ws3[r_idx]:
            c.fill = warn_fill

for col in ws3.columns:
    max_len = max(len(str(c.value or "")) for c in col)
    ws3.column_dimensions[get_column_letter(col[0].column)].width = min(max(max_len + 2, 10), 60)

out_path = out_dir / "FOOTNOTES_INTEGRITY_VALIDATION.xlsx"
wb.save(out_path)
print(f"\nSaved {out_path}")

# Print missing detail for F-002
print(f"\nF-002 missing bodies (refs in body, no footnote text): {r2.get('missing_bodies', [])[:20]}")
print(f"F-002 uncalled bodies: {r2.get('uncalled_bodies', [])[:20]}")
