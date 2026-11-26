"""
Refined structure extractor using Word heading styles + text patterns.
Produces an enriched DRAFT_STRUCTURE_MAP.xlsx
"""
import zipfile, re
from pathlib import Path
from lxml import etree as ET
from docx import Document
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from collections import Counter

OUT = Path(r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\01_OUTPUTS")
XMLNS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": XMLNS}

docx_path = r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\الخطة والاطروحه كامله.docx"

doc = Document(docx_path)
paras = doc.paragraphs

# ---- STEP 1: Identify all headings by style and text ----
def classify(text, style_name):
    """Return (level 1-5, kind-label) or (0,'')"""
    t = text.strip()
    s = str(style_name).lower()

    # Word built-in heading styles
    if "heading 1" in s or "عنوان 1" in s:
        return 1, "باب"
    if "heading 2" in s or "عنوان 2" in s:
        return 2, "فصل"
    if "heading 3" in s or "عنوان 3" in s:
        return 3, "مبحث"
    if "heading 4" in s or "عنوان 4" in s:
        return 4, "مطلب"
    if "heading 5" in s or "عنوان 5" in s:
        return 5, "فقرة رئيسية"

    # Text-based patterns
    if re.match(r"الباب\s+(الأول|الثاني|الثالث|الرابع|الخامس)\b", t):
        return 1, "باب"
    if re.match(r"التمهيد(\s|$)", t):
        return 2, "فصل"
    if re.match(r"الفصل\s+(الأول|الثاني|الثالث|الرابع|الخامس|السادس|السابع|الثامن|التاسع|العاشر)\b", t):
        return 2, "فصل"
    if re.match(r"المبحث\s+(الأول|الثاني|الثالث|الرابع|الخامس|السادس)\b", t):
        return 3, "مبحث"
    if re.match(r"المطلب\s+(الأول|الثاني|الثالث|الرابع|الخامس|السادس|السابع)\b", t):
        return 4, "مطلب"
    if re.match(r"خاتمة\s+(الفصل|التمهيد|الباب|الأطروحة)\b", t):
        return 4, "خاتمة"
    if re.match(r"مقدمة\s+(الفصل|التمهيد)\b", t):
        return 4, "مقدمة"

    return 0, ""

# Get fn refs per para index
with zipfile.ZipFile(docx_path) as z:
    doc_tree = ET.fromstring(z.read("word/document.xml"))
body_paras_xml = doc_tree.xpath(".//w:body/w:p", namespaces=NS)
fn_refs_map = {}
for i, p in enumerate(body_paras_xml):
    refs = [r for r in p.xpath(".//w:footnoteReference", namespaces=NS)
            if not r.xpath("ancestor::w:del", namespaces=NS)]
    if refs:
        fn_refs_map[i] = len(refs)

# Count styles for diagnostics
style_counter = Counter()
for p in paras:
    sn = p.style.name if p.style else "(none)"
    style_counter[sn] += 1

print("Top 20 styles:")
for s, c in style_counter.most_common(20):
    print(f"  {c:4d}  {s}")

# ---- STEP 2: Build structure ----
structure = []
bab_n = ch_n = sec_n = sub_n = 0
path_now = {"bab": "", "ch": "", "sec": "", "sub": ""}

for para_idx, para in enumerate(paras):
    text = para.text.strip()
    style = para.style.name if para.style else ""
    level, kind = classify(text, style)
    if level == 0 or not text:
        continue

    # Close previous
    if structure:
        prev = structure[-1]
        if prev["para_end"] is None:
            prev["para_end"] = para_idx
            prev["paragraph_count"] = para_idx - prev["para_start"]
            prev["fn_count"] = sum(fn_refs_map.get(i, 0) for i in range(prev["para_start"], para_idx))

    if level == 1:
        bab_n += 1; ch_n = sec_n = sub_n = 0
        path_now = {"bab": text, "ch": "", "sec": "", "sub": ""}
        sid = f"BAB{bab_n:02d}"
    elif level == 2:
        ch_n += 1; sec_n = sub_n = 0
        path_now["ch"] = text; path_now["sec"] = ""; path_now["sub"] = ""
        sid = f"CH{ch_n:02d}"
    elif level == 3:
        sec_n += 1; sub_n = 0
        path_now["sec"] = text; path_now["sub"] = ""
        sid = f"CH{ch_n:02d}-SEC{sec_n:02d}"
    elif level == 4:
        sub_n += 1
        path_now["sub"] = text
        sid = f"CH{ch_n:02d}-SEC{sec_n:02d}-SUB{sub_n:02d}"
    else:
        sid = f"CH{ch_n:02d}-SEC{sec_n:02d}-SUB{sub_n:02d}-{len(structure)+1}"

    structure.append({
        "section_id": sid, "bab": path_now["bab"], "chapter": path_now["ch"],
        "section": path_now["sec"], "sub_section": path_now["sub"] if level >= 4 else "",
        "title": text, "hierarchy_level": level, "kind": kind,
        "para_start": para_idx, "para_end": None,
        "paragraph_count": None, "fn_count": None,
    })

# Close last
if structure:
    prev = structure[-1]
    prev["para_end"] = len(paras)
    prev["paragraph_count"] = len(paras) - prev["para_start"]
    prev["fn_count"] = sum(fn_refs_map.get(i, 0) for i in range(prev["para_start"], len(paras)))

counts = Counter(s["hierarchy_level"] for s in structure)
print(f"\nStructural nodes: {dict(counts)}")
print(f"Total: {len(structure)}")

# Level 2 and 3 entries
for s in structure:
    if s["hierarchy_level"] <= 3:
        print(f"  L{s['hierarchy_level']} [{s['section_id']}] p={s['paragraph_count']} fn={s['fn_count']} | {s['title'][:70]}")

# ---- Build Excel ----
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "DRAFT_STRUCTURE_MAP"

headers = [
    "section_id", "bab", "chapter", "section", "sub_section",
    "title", "hierarchy_level", "kind",
    "para_start", "para_end", "paragraph_count", "fn_count",
    "subjects_main", "linked_evidence_count", "structural_function", "notes"
]

hdr_fill = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid")
hdr_font = Font(bold=True, color="FFFFFF", size=11)
level_fills = {
    1: PatternFill(start_color="B8CCE4", end_color="B8CCE4", fill_type="solid"),
    2: PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid"),
    3: PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid"),
    4: PatternFill(start_color="FFD7E9", end_color="FFD7E9", fill_type="solid"),
    5: PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid"),
}

ws.append(headers)
for c in ws[1]:
    c.fill = hdr_fill; c.font = hdr_font
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

# Map chapter number to canonical chapter name
ch_canon = {
    1: "التمهيد التوثيقي والمنهجي",
    2: "الفصل الأول: النسق الديني",
    3: "الفصل الثاني: النسق الاجتماعي والأخلاقي",
    4: "الفصل الثالث: النسق السياسي",
    5: "الفصل الرابع: النسق الاقتصادي",
    6: "الفصل الخامس: النسق القبلي المضمر",
    7: "الفصل السادس: النسق الذكوري وتمثلات السلطة",
    8: "الفصل السابع: المخيال الرمزي",
    9: "الفصل الثامن: النسق الحضاري",
}

for s in structure:
    ws.append([
        s["section_id"], s["bab"], s["chapter"], s["section"], s["sub_section"],
        s["title"], s["hierarchy_level"], s["kind"],
        s["para_start"], s["para_end"], s["paragraph_count"], s["fn_count"],
        "", "", "", ""
    ])
    r = ws.max_row
    lvl = s["hierarchy_level"]
    for c in ws[r]:
        c.fill = level_fills.get(lvl, PatternFill())
        c.font = Font(bold=(lvl <= 2), size=10)
        c.alignment = Alignment(horizontal="right", vertical="center", wrap_text=True)

ws.freeze_panes = "A2"
for col in ws.columns:
    max_len = max(len(str(c.value or "")) for c in col)
    ws.column_dimensions[get_column_letter(col[0].column)].width = min(max(max_len + 3, 10), 55)

out_path = OUT / "DRAFT_STRUCTURE_MAP.xlsx"
wb.save(out_path)
print(f"\nSaved {out_path}")
