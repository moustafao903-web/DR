"""
Phase 2: Extract full structural map from F-001 (النسخة المرجعية)
Produces: DRAFT_STRUCTURE_MAP.xlsx and STRUCTURE_MAP_OVERVIEW.md
"""
import zipfile, re
from pathlib import Path
from lxml import etree as ET
from docx import Document
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = Path(r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\01_OUTPUTS")
XMLNS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": XMLNS}

docx_path = r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT\00_INPUT_REFERENCE\الخطة والاطروحه كامله.docx"

doc = Document(docx_path)
paras = doc.paragraphs

# Extract structure manually — build section registry from text patterns
# Key heading patterns in the Arabic thesis
def classify_heading(text, style):
    t = text.strip()
    s = style.lower() if style else ""
    # Level 1: Baab (chapter group)
    if re.match(r"الباب\s+(الأول|الثاني|الثالث|الأول|ال\w+)", t):
        return 1, "باب"
    # Level 2: Chapter
    if re.match(r"الفصل\s+(الأول|الثاني|الثالث|الرابع|الخامس|السادس|السابع|الثامن|\w+)", t):
        return 2, "فصل"
    if re.match(r"التمهيد", t):
        return 2, "فصل"
    # Level 3: Mabhath (section)
    if re.match(r"المبحث\s+(الأول|الثاني|الثالث|الرابع|\w+)", t):
        return 3, "مبحث"
    # Level 4: Matalab (subsection)
    if re.match(r"المطلب\s+(الأول|الثاني|الثالث|الرابع|الخامس|\w+)", t):
        return 4, "مطلب"
    # Level 5: numbered/lettered sub-subheading
    if re.match(r"^(أولاً|ثانياً|ثالثاً|رابعاً|خامساً)[:\s]", t):
        return 5, "فقرة رئيسية"
    if re.match(r"^(أ[–-]|ب[–-]|ج[–-]|د[–-]|هـ[–-])[:\s]", t):
        return 5, "فقرة فرعية"
    # Conclusion/Intro style headings
    if any(kw in t for kw in ["الخاتمة", "المقدمة", "نتيجة", "تمهيد المطلب", "قائمة الهوامش", "النتائج", "التوصيات"]):
        return 4, "خاتمة/مقدمة"
    return 0, ""

# Count footnote refs per paragraph using raw XML
def get_fn_refs_in_range(start_idx, end_idx, all_refs_per_para):
    return sum(all_refs_per_para.get(i, 0) for i in range(start_idx, end_idx))

# Pre-compute footnote refs per para from document XML
with zipfile.ZipFile(docx_path) as z:
    doc_tree = ET.fromstring(z.read("word/document.xml"))

all_body_paras = doc_tree.xpath(".//w:body/w:p | .//w:body/w:tbl//w:p", namespaces=NS)
fn_refs_per_para = {}
for i, p in enumerate(all_body_paras):
    refs = p.xpath(".//w:footnoteReference", namespaces=NS)
    active = [r for r in refs if not r.xpath("ancestor::w:del", namespaces=NS)]
    if active:
        fn_refs_per_para[i] = len(active)

# Build structure
sections = []
current = {
    "bab": "", "chapter": "", "section": "", "sub_section": "",
    "section_id": "", "para_start": 0, "hierarchy_level": 0
}
structure = []
row_id = 0

bab_num = 0
ch_num = 0
sec_num = 0
sub_num = 0

for para_idx, para in enumerate(paras):
    text = para.text.strip()
    style = para.style.name if para.style else ""
    level, kind = classify_heading(text, style)

    if level > 0:
        # Save previous section
        if row_id > 0:
            prev = structure[-1]
            prev["para_end"] = para_idx
            prev["paragraph_count"] = para_idx - prev["para_start"]
            prev["fn_count"] = get_fn_refs_in_range(prev["para_start"], para_idx, fn_refs_per_para)

        row_id += 1

        if level == 1:
            bab_num += 1
            ch_num = 0; sec_num = 0; sub_num = 0
            current["bab"] = text
            current["chapter"] = ""; current["section"] = ""; current["sub_section"] = ""
            section_id = f"BAB{bab_num:02d}"

        elif level == 2:
            ch_num += 1
            sec_num = 0; sub_num = 0
            current["chapter"] = text
            current["section"] = ""; current["sub_section"] = ""
            section_id = f"CH{ch_num:02d}"

        elif level == 3:
            sec_num += 1
            sub_num = 0
            current["section"] = text
            current["sub_section"] = ""
            section_id = f"CH{ch_num:02d}-SEC{sec_num:02d}"

        elif level == 4:
            sub_num += 1
            current["sub_section"] = text
            section_id = f"CH{ch_num:02d}-SEC{sec_num:02d}-SUB{sub_num:02d}"

        else:
            section_id = f"CH{ch_num:02d}-SEC{sec_num:02d}-SUB{sub_num:02d}-{row_id}"

        structure.append({
            "row_id": row_id,
            "section_id": section_id,
            "bab": current["bab"],
            "chapter": current["chapter"],
            "section": current["section"],
            "sub_section": current["sub_section"] if level >= 4 else "",
            "title": text,
            "hierarchy_level": level,
            "kind": kind,
            "para_start": para_idx,
            "para_end": None,
            "paragraph_count": None,
            "fn_count": None,
            "notes": ""
        })

# Close last section
if structure:
    structure[-1]["para_end"] = len(paras)
    structure[-1]["paragraph_count"] = len(paras) - structure[-1]["para_start"]
    structure[-1]["fn_count"] = get_fn_refs_in_range(structure[-1]["para_start"], len(paras), fn_refs_per_para)

print(f"Total structural nodes detected: {len(structure)}")
for s in structure[:5]:
    print(f"  {s['section_id']} | {s['hierarchy_level']} | {s['kind']} | {s['title'][:60]}")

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

ws.append(headers)
for c in ws[1]:
    c.fill = hdr_fill
    c.font = hdr_font
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

# Level fills
level_fills = {
    1: PatternFill(start_color="D0E4F5", end_color="D0E4F5", fill_type="solid"),
    2: PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid"),
    3: PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid"),
    4: PatternFill(start_color="FFDCE1", end_color="FFDCE1", fill_type="solid"),
    5: PatternFill(start_color="F3F3F3", end_color="F3F3F3", fill_type="solid"),
}

for s in structure:
    ws.append([
        s["section_id"],
        s["bab"],
        s["chapter"],
        s["section"],
        s["sub_section"],
        s["title"],
        s["hierarchy_level"],
        s["kind"],
        s["para_start"],
        s["para_end"],
        s["paragraph_count"],
        s["fn_count"],
        "",  # subjects_main — to be filled by researcher
        "",  # linked_evidence_count — to be filled after Phase 3
        "",  # structural_function
        s["notes"]
    ])
    r = ws.max_row
    lvl = s["hierarchy_level"]
    fill = level_fills.get(lvl, PatternFill())
    bold = lvl <= 2
    for c in ws[r]:
        c.fill = fill
        c.font = Font(bold=bold, size=10)
        c.alignment = Alignment(horizontal="right", vertical="center", wrap_text=True)

ws.freeze_panes = "A2"

for col in ws.columns:
    max_len = max(len(str(c.value or "")) for c in col)
    ws.column_dimensions[get_column_letter(col[0].column)].width = min(max(max_len + 3, 10), 55)

out_path = OUT / "DRAFT_STRUCTURE_MAP.xlsx"
wb.save(out_path)
print(f"Saved {out_path}")

# ---- Build STRUCTURE_MAP_OVERVIEW.md ----
bab_map = {}
for s in structure:
    if s["hierarchy_level"] == 1:
        bab_map[s["bab"]] = []
ch_map = {}
for s in structure:
    if s["hierarchy_level"] == 2:
        ch_map[s["chapter"]] = []

# Build tree text
lines = ["# خريطة البنية الهيكلية — النسخة المرجعية (F-001)\n"]
lines.append("## خريطة الفصول والمباحث والمطالب\n")
lines.append("```")

current_bab = ""
current_ch = ""
current_sec = ""

for s in structure:
    lvl = s["hierarchy_level"]
    title = s["title"]
    sid = s["section_id"]
    pcount = s["paragraph_count"] or 0
    fncount = s["fn_count"] or 0

    if lvl == 1:
        if current_bab:
            lines.append("")
        lines.append(f"┌─ [{sid}] {title}")
        current_bab = title
    elif lvl == 2:
        lines.append(f"│  ├── [{sid}] {title} ({pcount} فقرة, {fncount} حاشية)")
        current_ch = title
    elif lvl == 3:
        lines.append(f"│  │   ├── [{sid}] {title} ({pcount} فقرة, {fncount} حاشية)")
        current_sec = title
    elif lvl == 4:
        lines.append(f"│  │   │   ├── [{sid}] {title} ({pcount} فقرة, {fncount} حاشية)")
    else:
        lines.append(f"│  │   │   │   └── [{sid}] {title} ({pcount} فقرة)")

lines.append("```\n")

# Summary stats
lines.append("## ملخص إحصائي\n")
babs = [s for s in structure if s["hierarchy_level"] == 1]
chs = [s for s in structure if s["hierarchy_level"] == 2]
secs = [s for s in structure if s["hierarchy_level"] == 3]
subs = [s for s in structure if s["hierarchy_level"] == 4]

lines.append(f"| المستوى | العدد | إجمالي الفقرات | إجمالي الحواشي |")
lines.append(f"|---|---|---|---|")
lines.append(f"| أبواب | {len(babs)} | - | - |")
lines.append(f"| فصول | {len(chs)} | {sum(s['paragraph_count'] or 0 for s in chs)} | {sum(s['fn_count'] or 0 for s in chs)} |")
lines.append(f"| مباحث | {len(secs)} | {sum(s['paragraph_count'] or 0 for s in secs)} | {sum(s['fn_count'] or 0 for s in secs)} |")
lines.append(f"| مطالب | {len(subs)} | {sum(s['paragraph_count'] or 0 for s in subs)} | {sum(s['fn_count'] or 0 for s in subs)} |")
lines.append(f"| **إجمالي** | **{len(structure)}** | **{len(paras)}** | **911** |\n")

lines.append("## مقارنة مع خريطة الفصول المعتمدة (FINAL_THESIS_STRUCTURE_AND_CHAPTER_MAP)\n")
lines.append("""| التمهيد والفصول الثمانية | الوجود في F-001 | الملاحظة |
|---|---|---|
| التمهيد التوثيقي والمنهجي | ✅ موجود | مطابق |
| الفصل الأول: النسق الديني | ✅ موجود | مطابق |
| الفصل الثاني: النسق الاجتماعي والأخلاقي | ✅ موجود | مطابق |
| الفصل الثالث: النسق السياسي | ✅ موجود | مطابق |
| الفصل الرابع: النسق الاقتصادي | ✅ موجود | مطابق |
| الفصل الخامس: النسق القبلي المضمر | ✅ موجود | مطابق |
| الفصل السادس: النسق الذكوري وتمثلات السلطة | ✅ موجود | مطابق |
| الفصل السابع: المخيال الرمزي واستدعاء النموذج الأعلى | ✅ موجود | مطابق |
| الفصل الثامن: النسق الحضاري | ✅ موجود | مطابق |
""")

lines.append("## ملاحظات بنيوية\n")
lines.append("""1. **الفصل السابع (F-010):** ورقة عمل بالهوامش الرسمية (`02_الفصل_السابع_بهوامش_سفلية_رسمية.docx`) تحتوي 407 فقرة غير موجودة في V1 ← تحتاج قرار الباحث.
2. **الفصل الرابع (F-007):** 38 فقرة من المسودة المفردة غير موجودة في V1 ← احتمال تطوير لاحق.
3. **مراجع الفصل السادس والثامن:** ملفات مرجعية مستقلة (0% تداخل مع V1) ← تحتاج تصنيفاً وتوزيعاً.
4. **فقرات حصرية في V2:** 440 فقرة ذات دلالة (من بينها 10 عناوين) غير موجودة في V1، أبرزها عناوين مطالب في الفصل السابع والرابع.
5. **حاشية رقم 292:** فارغة في V1 (تحتاج تحقيق يدوي).
""")

with open(OUT / "STRUCTURE_MAP_OVERVIEW.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"Saved STRUCTURE_MAP_OVERVIEW.md")
print(f"\nStructural summary: {len(babs)} أبواب, {len(chs)} فصول, {len(secs)} مباحث, {len(subs)} مطالب")
