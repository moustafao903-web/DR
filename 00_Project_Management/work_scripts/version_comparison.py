"""
Deep version comparison between F-001 and F-002 and individual chapter files.
Produces DRAFT_VERSION_DIFFERENCES.xlsx and REFERENCE_VERSION_VALIDATION_REPORT.md
"""
import zipfile, re, hashlib
from lxml import etree as ET
from difflib import SequenceMatcher
from pathlib import Path
from collections import Counter
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from docx import Document

XMLNS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": XMLNS}
OUT = Path(r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\01_OUTPUTS")

def get_paras_with_meta(docx_path):
    """Return list of dicts with text, style, fn_refs, is_heading"""
    doc = Document(docx_path)
    result = []
    for i, para in enumerate(doc.paragraphs):
        txt = para.text.strip()
        style = para.style.name if para.style else ""
        is_heading = "heading" in style.lower() or "عنوان" in style or txt.startswith("الفصل") or txt.startswith("المبحث") or txt.startswith("المطلب")
        result.append({
            "idx": i,
            "text": txt,
            "style": style,
            "is_heading": is_heading,
            "word_count": len(txt.split()) if txt else 0
        })
    return result

def norm_text(s):
    s = str(s or "")
    s = s.replace("\u0640", "")
    s = re.sub(r"[\u064B-\u065F\u0670\u06D6-\u06ED]", "", s)
    s = s.translate(str.maketrans("أإآٱ", "اااا")).replace("ى", "ي")
    s = re.sub(r"[^\w\u0600-\u06FF]+", " ", s, flags=re.UNICODE)
    return re.sub(r"\s+", " ", s).strip().lower()

def sha_text(s):
    return hashlib.md5(norm_text(s).encode("utf-8")).hexdigest()

def get_footnote_texts(docx_path):
    """Return dict of fn_id -> text from footnotes.xml"""
    result = {}
    try:
        with zipfile.ZipFile(docx_path) as z:
            fn_tree = ET.fromstring(z.read("word/footnotes.xml"))
        for fn in fn_tree.xpath(".//w:footnote", namespaces=NS):
            fn_id = fn.get(f"{{{XMLNS}}}id")
            fn_type = fn.get(f"{{{XMLNS}}}type")
            body = "".join(fn.itertext()).strip()
            if fn_type not in ["separator", "continuationSeparator"]:
                result[fn_id] = body
    except Exception:
        pass
    return result

def get_headings(paras):
    return [p for p in paras if p["is_heading"] and p["text"]]

v1_path = r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\الخطة والاطروحه كامله.docx"
v2_path = r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\MASTER_THESIS_COMPLETE_DRAFT.docx"

chapter_files = {
    "F-003 (تمهيد)":    r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\01_التمهيد_التوثيقي_والمنهجي.docx",
    "F-004 (ف1)":       r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\02_الفصل_الأول_النسق_الديني.docx",
    "F-005 (ف2)":       r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\03_الفصل_الثاني_النسق_الاجتماعي_والأخلاقي.docx",
    "F-006 (ف3)":       r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\04_الفصل_الثالث_النسق_السياسي.docx",
    "F-007 (ف4)":       r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\05_الفصل_الرابع_النسق_الاقتصادي.docx",
    "F-008 (ف5)":       r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\06_الفصل_الخامس_النسق_القبلي_المضمر.docx",
    "F-009 (ف6)":       r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\07_الفصل_السادس_النسق_الذكوري_وتمثلات_السلطة.docx",
    "F-010 (ف7)":       r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\08_الفصل_السابع_المخيال_الرمزي_واستدعاء_النموذج_الأعلى.docx",
    "F-011 (ف8)":       r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\مسودة الفصل 8.docx",
}
# Extra files found in audit
extra_files = {
    "مراجع الفصل السادس":  r"F:\DR\05_Chapter_Evidence\CH06_Gender_Power_System\02_Witnesses\مراجع الفصل السادس .docx",
    "الفصل السابع بهوامش": r"F:\DR\05_Chapter_Evidence\CH07_Symbolic_Imaginary_System\04_Reviews\02_الفصل_السابع_بهوامش_سفلية_رسمية.docx",
    "مراجع الفصل 8":       r"F:\DR\05_Chapter_Evidence\CH08_Civilizational_System\02_Witnesses\مراجع الفصل 8.docx",
}

print("Loading V1...")
v1_paras = get_paras_with_meta(v1_path)
print(f"V1 paragraphs: {len(v1_paras)}")
print("Loading V2...")
v2_paras = get_paras_with_meta(v2_path)
print(f"V2 paragraphs: {len(v2_paras)}")

# --- COMPARISON: V1 vs V2 ---
v1_hashes = {sha_text(p["text"]): p for p in v1_paras if p["text"]}
v2_hashes = {sha_text(p["text"]): p for p in v2_paras if p["text"]}

v1_only_hashes = set(v1_hashes.keys()) - set(v2_hashes.keys())
v2_only_hashes = set(v2_hashes.keys()) - set(v1_hashes.keys())
both_hashes = set(v1_hashes.keys()) & set(v2_hashes.keys())

v1_only_paras = [v1_hashes[h] for h in v1_only_hashes]
v2_only_paras = [v2_hashes[h] for h in v2_only_hashes]
both_paras = [v1_hashes[h] for h in both_hashes]

print(f"Paras in V1 only (not in V2): {len(v1_only_paras)}")
print(f"Paras in V2 only (not in V1): {len(v2_only_paras)}")
print(f"Paras in both: {len(both_paras)}")

# Footnote comparison
v1_fns = get_footnote_texts(v1_path)
v2_fns = get_footnote_texts(v2_path)
v1_fn_texts = set(norm_text(t) for t in v1_fns.values() if t)
v2_fn_texts = set(norm_text(t) for t in v2_fns.values() if t)
fn_in_v1_not_v2 = v1_fn_texts - v2_fn_texts
fn_in_v2_not_v1 = v2_fn_texts - v1_fn_texts

print(f"Footnote texts in V1 not in V2: {len(fn_in_v1_not_v2)}")
print(f"Footnote texts in V2 not in V1: {len(fn_in_v2_not_v1)}")

# --- Chapter files comparison vs V1 ---
print("\nComparing chapter files vs V1...")
ch_comparison = {}
for label, path in chapter_files.items():
    ch_paras = get_paras_with_meta(path)
    ch_hashes = {sha_text(p["text"]): p for p in ch_paras if p["text"]}
    ch_in_v1 = sum(1 for h in ch_hashes if h in v1_hashes)
    ch_not_in_v1 = sum(1 for h in ch_hashes if h not in v1_hashes)
    ch_comparison[label] = {
        "total": len(ch_paras),
        "text_paras": len(ch_hashes),
        "in_v1": ch_in_v1,
        "not_in_v1": ch_not_in_v1,
        "coverage": f"{100*ch_in_v1//max(len(ch_hashes),1)}%"
    }
    print(f"  {label}: total={len(ch_paras)}, in_V1={ch_in_v1}, not_in_V1={ch_not_in_v1}, coverage={ch_comparison[label]['coverage']}")

print("\nComparing extra files vs V1...")
for label, path in extra_files.items():
    ch_paras = get_paras_with_meta(path)
    ch_hashes = {sha_text(p["text"]): p for p in ch_paras if p["text"]}
    ch_in_v1 = sum(1 for h in ch_hashes if h in v1_hashes)
    ch_not_in_v1 = sum(1 for h in ch_hashes if h not in v1_hashes)
    pct = 100*ch_in_v1//max(len(ch_hashes),1)
    print(f"  {label}: total={len(ch_paras)}, in_V1={ch_in_v1}, not_in_V1={ch_not_in_v1}, coverage={pct}%")
    ch_comparison[label] = {
        "total": len(ch_paras),
        "text_paras": len(ch_hashes),
        "in_v1": ch_in_v1,
        "not_in_v1": ch_not_in_v1,
        "coverage": f"{pct}%"
    }

# ---- Build Excel ----
wb = openpyxl.Workbook()
wb.remove(wb.active)

hdr_fill = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid")
hdr_font = Font(bold=True, color="FFFFFF", size=11)
ok_fill = PatternFill(start_color="D9EAD3", end_color="D9EAD3", fill_type="solid")
warn_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
err_fill = PatternFill(start_color="FFCDD2", end_color="FFCDD2", fill_type="solid")

def style_header(ws):
    for c in ws[1]:
        c.fill = hdr_fill
        c.font = hdr_font
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

def auto_col_width(ws, min_w=10, max_w=70):
    for col in ws.columns:
        max_len = max(len(str(c.value or "")) for c in col)
        ws.column_dimensions[get_column_letter(col[0].column)].width = min(max(max_len + 3, min_w), max_w)

# --- SHEET 1: V1-only paras ---
ws = wb.create_sheet("V1_ONLY_PARAS")
ws.append(["idx_v1", "style", "is_heading", "text_first_200"])
style_header(ws)
for p in sorted(v1_only_paras, key=lambda x: x["idx"]):
    ws.append([p["idx"], p["style"], "نعم" if p["is_heading"] else "لا", p["text"][:200]])
auto_col_width(ws)

# --- SHEET 2: V2-only paras ---
ws = wb.create_sheet("V2_ONLY_PARAS")
ws.append(["idx_v2", "style", "is_heading", "text_first_200"])
style_header(ws)
for p in sorted(v2_only_paras, key=lambda x: x["idx"]):
    ws.append([p["idx"], p["style"], "نعم" if p["is_heading"] else "لا", p["text"][:200]])
auto_col_width(ws)

# --- SHEET 3: Chapter file comparison ---
ws = wb.create_sheet("CHAPTER_FILES_VS_V1")
ws.append(["الملف", "إجمالي الفقرات", "فقرات بنص", "موجود في V1", "غير موجود في V1", "نسبة التغطية"])
style_header(ws)
for label, data in ch_comparison.items():
    ws.append([label, data["total"], data["text_paras"], data["in_v1"], data["not_in_v1"], data["coverage"]])
    r = ws.max_row
    pct_val = data["in_v1"] / max(data["text_paras"], 1)
    fill = ok_fill if pct_val >= 0.8 else (warn_fill if pct_val >= 0.5 else err_fill)
    for c in ws[r]:
        c.fill = fill
        c.alignment = Alignment(horizontal="center", vertical="center")
auto_col_width(ws)

# --- SHEET 4: Footnote comparison ---
ws = wb.create_sheet("FOOTNOTE_COMPARISON")
ws.append(["fn_id_v1", "text_v1_first_200", "fn_id_v2", "text_v2_first_200", "match_status"])
style_header(ws)
# Show all V1 footnotes and try to find match in V2
for fn_id in sorted(v1_fns.keys(), key=lambda x: int(x) if x.isdigit() else 99999):
    v1_text = v1_fns[fn_id]
    v1_norm = norm_text(v1_text)
    # Find match in V2 by text
    matched_v2_id = None
    matched_v2_text = None
    for v2_id, v2_text in v2_fns.items():
        if norm_text(v2_text) == v1_norm and v1_norm:
            matched_v2_id = v2_id
            matched_v2_text = v2_text
            break
    if matched_v2_id:
        status = "مطابق" if fn_id == matched_v2_id else f"مطابق (بمعرف مختلف: V2={matched_v2_id})"
        ws.append([fn_id, v1_text[:200], matched_v2_id, (matched_v2_text or "")[:200], status])
        ws[ws.max_row][4].fill = ok_fill
    else:
        status = "موجود في V1 فقط (غائب في V2)"
        ws.append([fn_id, v1_text[:200], "", "", status])
        ws[ws.max_row][4].fill = err_fill
auto_col_width(ws)

out_xlsx = OUT / "DRAFT_VERSION_DIFFERENCES.xlsx"
wb.save(out_xlsx)
print(f"\nSaved {out_xlsx}")

# ---- Quick summary numbers for report ----
# V1 headings
v1_headings = get_headings(v1_paras)
v2_headings = get_headings(v2_paras)
print(f"\nV1 headings count: {len(v1_headings)}")
print(f"V2 headings count: {len(v2_headings)}")
print("V1 headings sample:", [h["text"][:60] for h in v1_headings[:10]])
print("V2 headings sample:", [h["text"][:60] for h in v2_headings[:10]])

# How many V1-only paras are non-empty significant (>5 words)
sig_v1_only = [p for p in v1_only_paras if p["word_count"] >= 5]
sig_v2_only = [p for p in v2_only_paras if p["word_count"] >= 5]
print(f"\nSignificant paras (>=5 words) in V1 only: {len(sig_v1_only)}")
print(f"Significant paras (>=5 words) in V2 only: {len(sig_v2_only)}")

# Heading-level paras in V1 only
hdg_v1_only = [p for p in v1_only_paras if p["is_heading"]]
hdg_v2_only = [p for p in v2_only_paras if p["is_heading"]]
print(f"Heading-level paras in V1 only: {len(hdg_v1_only)} -> {[p['text'][:60] for p in hdg_v1_only[:10]]}")
print(f"Heading-level paras in V2 only: {len(hdg_v2_only)} -> {[p['text'][:60] for p in hdg_v2_only[:10]]}")
