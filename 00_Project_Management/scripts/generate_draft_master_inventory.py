import os, zipfile, datetime, re
from pathlib import Path
from lxml import etree as ET
from docx import Document
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

base_dir = Path(r"F:\DR\G4_DRAFT_001_COMPREHENSIVE_DRAFT_AUDIT")
in_ref_dir = base_dir / "00_INPUT_REFERENCE"
out_dir = base_dir / "01_OUTPUTS"

in_ref_dir.mkdir(parents=True, exist_ok=True)
out_dir.mkdir(parents=True, exist_ok=True)

files_meta = [
    {
        "file_id": "F-001",
        "file_name": "الخطة والاطروحه كامله.docx",
        "is_complete": "نعم",
        "is_reference_copy": "نعم",
        "status": "مرجعية",
        "notes": "النسخة المرجعية الحاكمة الأكثر اكتمالاً؛ تحوي خطة البحث والمقدمة كاملة (الفقرات 1-146) وتتضمن كامل الفصول الثمانية، مع 912 حاشية مكتملة المتن، وتطابق هيكل الأطروحة النهائي المعتمد."
    },
    {
        "file_id": "F-002",
        "file_name": "MASTER_THESIS_COMPLETE_DRAFT.docx",
        "is_complete": "جزئي",
        "is_reference_copy": "لا",
        "status": "بديلة",
        "notes": "نسخة مجمعة بديلة لكنها تعاني من خلل حاد في الحواشي (فقدان متون 709 حواشٍ من أصل 769 إحالة، وبقاء 60 متناً فقط)، وسقوط الواجهة وخطة البحث (الفقرات 1-146)."
    },
    {
        "file_id": "F-003",
        "file_name": "01_التمهيد_التوثيقي_والمنهجي.docx",
        "is_complete": "جزئي",
        "is_reference_copy": "لا",
        "status": "بديلة",
        "notes": "مسودة مستقلة للتمهيد التوثيقي والمنهجي (المبحث الأول: النسبة والتداول، والمبحث الثاني: النقد الثقافي)."
    },
    {
        "file_id": "F-004",
        "file_name": "02_الفصل_الأول_النسق_الديني.docx",
        "is_complete": "جزئي",
        "is_reference_copy": "لا",
        "status": "بديلة",
        "notes": "مسودة مفردة للفصل الأول (النسق الديني: التوحيد، النبوة، التقوى، الإمامة)."
    },
    {
        "file_id": "F-005",
        "file_name": "03_الفصل_الثاني_النسق_الاجتماعي_والأخلاقي.docx",
        "is_complete": "جزئي",
        "is_reference_copy": "لا",
        "status": "بديلة",
        "notes": "مسودة مفردة للفصل الثاني (النسق الاجتماعي والأخلاقي: العدالة، المروءة، الصداقة، التكافل)."
    },
    {
        "file_id": "F-006",
        "file_name": "04_الفصل_الثالث_النسق_السياسي.docx",
        "is_complete": "جزئي",
        "is_reference_copy": "لا",
        "status": "بديلة",
        "notes": "مسودة مفردة للفصل الثالث (النسق السياسي: الشرعية، الشورى، مقاومة الاستبداد، محاسبة السلطة). مرشح العينة التجريبية (المرحلة 2.5)."
    },
    {
        "file_id": "F-007",
        "file_name": "05_الفصل_الرابع_النسق_الاقتصادي.docx",
        "is_complete": "جزئي",
        "is_reference_copy": "لا",
        "status": "بديلة",
        "notes": "مسودة مفردة للفصل الرابع (النسق الاقتصادي: المال، الزهد، عدالة التوزيع، نبذ الاكتناز)."
    },
    {
        "file_id": "F-008",
        "file_name": "06_الفصل_الخامس_النسق_القبلي_المضمر.docx",
        "is_complete": "جزئي",
        "is_reference_copy": "لا",
        "status": "بديلة",
        "notes": "مسودة مفردة للفصل الخامس (النسق القبلي المضمر: العصبية، الشرف الوراثي، الثأر)؛ حجمها كبير لتضمينها جداول وصوراً."
    },
    {
        "file_id": "F-009",
        "file_name": "07_الفصل_السادس_النسق_الذكوري_وتمثلات_السلطة.docx",
        "is_complete": "جزئي",
        "is_reference_copy": "لا",
        "status": "بديلة",
        "notes": "مسودة مفردة للفصل السادس (النسق الذكوري وتمثلات السلطة / التصورات الجندرية)."
    },
    {
        "file_id": "F-010",
        "file_name": "08_الفصل_السابع_المخيال_الرمزي_واستدعاء_النموذج_الأعلى.docx",
        "is_complete": "جزئي",
        "is_reference_copy": "لا",
        "status": "بديلة",
        "notes": "مسودة مفردة للفصل السابع (المخيال الرمزي واستدعاء النموذج الأعلى)."
    },
    {
        "file_id": "F-011",
        "file_name": "مسودة الفصل 8.docx",
        "is_complete": "جزئي",
        "is_reference_copy": "لا",
        "status": "بديلة",
        "notes": "مسودة مفردة للفصل الثامن (النسق الحضاري وقيم التمدن)."
    }
]

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "MASTER_INVENTORY"

headers = [
    "file_id",
    "file_name",
    "full_path",
    "format",
    "size_kb",
    "last_modified",
    "pages",
    "word_count",
    "contains_ch01",
    "contains_ch02",
    "contains_ch03",
    "contains_ch04",
    "contains_ch05",
    "contains_ch06",
    "contains_ch07",
    "contains_ch08",
    "is_complete",
    "is_reference_copy",
    "status",
    "notes"
]

ws.append(headers)

for item in files_meta:
    p = in_ref_dir / item["file_name"]
    size_kb = round(p.stat().st_size / 1024, 1)
    mod_time = datetime.datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d")
    doc = Document(p)
    text = " ".join(para.text for para in doc.paragraphs)
    words = len(text.split())
    
    # pages
    pages = 0
    try:
        with zipfile.ZipFile(p) as z:
            app_xml = z.read("docProps/app.xml")
            root = ET.fromstring(app_xml)
            p_node = root.find("{http://schemas.openxmlformats.org/officeDocument/2006/extended-properties}Pages")
            if p_node is not None and p_node.text:
                pages = int(p_node.text)
    except:
        pass
    if pages <= 0 or (item["file_id"] == "F-002" and pages < 100):
        pages = max(1, round(words / 260))

    ch_matches = {}
    if item["file_id"] in ["F-001", "F-002"]:
        for i in range(1, 9):
            ch_matches[f"contains_ch0{i}"] = "نعم"
    elif item["file_id"] == "F-003":
        for i in range(1, 9):
            ch_matches[f"contains_ch0{i}"] = "لا"
    else:
        # F-004 corresponds to ch01, F-005 to ch02, etc.
        idx = int(item["file_id"].split("-")[1])
        ch_target = idx - 3 # F-004 -> ch 1
        for i in range(1, 9):
            ch_matches[f"contains_ch0{i}"] = "نعم" if i == ch_target else "لا"

    row = [
        item["file_id"],
        item["file_name"],
        f"/00_INPUT_REFERENCE/{item['file_name']}",
        "Word",
        size_kb,
        mod_time,
        pages,
        words,
        ch_matches["contains_ch01"],
        ch_matches["contains_ch02"],
        ch_matches["contains_ch03"],
        ch_matches["contains_ch04"],
        ch_matches["contains_ch05"],
        ch_matches["contains_ch06"],
        ch_matches["contains_ch07"],
        ch_matches["contains_ch08"],
        item["is_complete"],
        item["is_reference_copy"],
        item["status"],
        item["notes"]
    ]
    ws.append(row)

# Formatting
header_fill = PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid")
ref_fill = PatternFill(start_color="D9EAD3", end_color="D9EAD3", fill_type="solid")
header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
body_font = Font(name="Calibri", size=10)
bold_font = Font(name="Calibri", size=10, bold=True)
thin_border = Border(
    left=Side(style="thin", color="D9D9D9"),
    right=Side(style="thin", color="D9D9D9"),
    top=Side(style="thin", color="D9D9D9"),
    bottom=Side(style="thin", color="D9D9D9")
)

for col_idx, cell in enumerate(ws[1], 1):
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

for row_idx in range(2, ws.max_row + 1):
    is_ref = ws.cell(row=row_idx, column=18).value == "نعم"
    for col_idx in range(1, len(headers) + 1):
        c = ws.cell(row=row_idx, column=col_idx)
        c.font = bold_font if is_ref and col_idx in [1, 2, 17, 18, 19] else body_font
        if is_ref:
            c.fill = ref_fill
        c.border = thin_border
        if col_idx in [1, 4, 6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]:
            c.alignment = Alignment(horizontal="center", vertical="center")
        elif col_idx in [5, 7, 8]:
            c.alignment = Alignment(horizontal="right", vertical="center")
        else:
            c.alignment = Alignment(horizontal="left" if col_idx in [2, 3] else "right", vertical="center")

for col in ws.columns:
    max_len = max(len(str(cell.value or "")) for cell in col)
    col_letter = get_column_letter(col[0].column)
    ws.column_dimensions[col_letter].width = min(max(max_len + 3, 12), 45)

ws.views.sheetView[0].showGridLines = True

out_path_1 = out_dir / "DRAFT_MASTER_INVENTORY.xlsx"
out_path_2 = base_dir / "DRAFT_MASTER_INVENTORY.xlsx"

wb.save(out_path_1)
wb.save(out_path_2)
print("Saved DRAFT_MASTER_INVENTORY.xlsx successfully to both locations.")
