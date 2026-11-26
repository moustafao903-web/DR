import os
import re
import glob
import pytest
from docx import Document
from docx.shared import Cm
import pyarabic.araby as araby


def get_latest_docx():
    """البحث عن أحدث ملف Word منسق في مجلد المشروع"""
    docx_files = [
        f for f in glob.glob("*.docx")
        if not os.path.basename(f).startswith("~$")
    ]
    if not docx_files:
        pytest.fail("فشل حرج: لم يتم إنشاء أي ملف Word (.docx) في مجلد المشروع!")
    return max(docx_files, key=os.path.getmtime)


@pytest.fixture(scope="module")
def target_doc():
    path = get_latest_docx()
    return Document(path), path


def extract_all_text(doc):
    """استخراج جميع النصوص من الفقرات والجداول داخل مستند Word"""
    full_text = []
    for para in doc.paragraphs:
        if para.text.strip():
            full_text.append(para.text)
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    full_text.append(cell.text)
    return "\n".join(full_text)


def test_01_file_exists_and_not_empty(target_doc):
    """التأكد من أن ملف الوورد موجود ويحتوي على محتوى حقيقي غير مختصر"""
    doc, path = target_doc
    text = extract_all_text(doc)
    assert len(text) > 1000, f"الملف {path} قصير جدًا أو فارغ! يُشتبه في قيام الوكيل بالحذف أو الاختصار."


def test_02_zero_empty_citations_or_placeholders(target_doc):
    """منع وجود أي أقواس حواشٍ فارغة () أو علامات مراجعة معلقة"""
    doc, _ = target_doc
    text = extract_all_text(doc)

    empty_parens = re.findall(r"\(\s*\)", text)
    assert len(empty_parens) == 0, f"تم العثور على {len(empty_parens)} استشهاد/قوس فارغ ()! يجب ملؤها من خوادم تراث والشاملة."

    forbidden_tags = ["[يُراجع]", "[تحتاج مراجعة]", "[بطاقة ناقصة]", "غير موجود بالخادم", "G5-001", "P03-T01"]
    for tag in forbidden_tags:
        assert tag not in text, f"تم العثور على وسم برمجي أو نقص غير محلول داخل النص: {tag}"


def test_03_zero_markdown_artifacts(target_doc):
    """التأكد من تنظيف النص تمامًا من رموز الماركداون البرمجية"""
    doc, _ = target_doc
    text = extract_all_text(doc)

    assert "**" not in text, "توجد رموز ماركداون (**) لم تُحذف من النص!"
    assert "##" not in text, "توجد رموز عناوين برمجية (##) لم تُحذف من النص!"
    assert "```" not in text, "توجد علامات كود برمجي (```) داخل ملف الرسالة!"


def test_04_no_hallucinated_foreign_sentences(target_doc):
    """منع تسرب جمل أجنبية عشوائية (مثل الهولندية أو الإنجليزية الطويلة) داخل متن الرسالة"""
    doc, _ = target_doc
    text = extract_all_text(doc)

    # رصد أي سلسلة متتالية من 4 كلمات لاتينية أو أكثر (باستثناء اسم الخط Traditional Arabic)
    cleaned_text = text.replace("Traditional Arabic", "")
    foreign_blocks = re.findall(r"(?:\b[A-Za-z]{3,}\b\s+){3,}\b[A-Za-z]{3,}\b", cleaned_text)
    assert len(foreign_blocks) == 0, f"تم رصد جمل أجنبية مقحمة داخل النص العربي: {foreign_blocks[:3]}"


def test_05_arabic_diacritics_present(target_doc):
    """التحقق من التزام الوكيل بضبط الشواهد بالشكل (وجود حركات التشكيل)"""
    doc, _ = target_doc
    text = extract_all_text(doc)

    diacritics_count = sum(1 for ch in text if araby.is_tashkeel(ch))
    assert diacritics_count >= 50, f"نسبة التشكيل منخفضة جدًا ({diacritics_count} حركة فقط)! يجب ضبط الآيات والأشعار بالشكل التام."


def test_06_dar_aluloom_typography_and_margins(target_doc):
    """التحقق من معايير كلية دار العلوم - جامعة المنيا (الخط والهوامش)"""
    doc, _ = target_doc

    # 1. فحص الهوامش (3.5 سم يمين للتجليد، و 2.5 سم لباقي الجهات مع سماحية 0.2 سم)
    section = doc.sections[0]
    right_cm = round(section.right_margin.cm, 1)
    left_cm = round(section.left_margin.cm, 1)
    top_cm = round(section.top_margin.cm, 1)
    bottom_cm = round(section.bottom_margin.cm, 1)

    assert 3.3 <= right_cm <= 3.7, f"الهامش الأيمن ({right_cm} سم) مخالف للمعتمد (3.5 سم)!"
    assert 2.3 <= left_cm <= 2.7, f"الهامش الأيسر ({left_cm} سم) مخالف للمعتمد (2.5 سم)!"
    assert 2.3 <= top_cm <= 2.7, f"الهامش العلوي ({top_cm} سم) مخالف للمعتمد (2.5 سم)!"
    assert 2.3 <= bottom_cm <= 2.7, f"الهامش السفلي ({bottom_cm} سم) مخالف للمعتمد (2.5 سم)!"

    # 2. فحص نوع الخط وحجمه في الفقرات
    wrong_fonts = []
    wrong_sizes = []
    allowed_sizes = {12.0, 14.0, 16.0, 18.0}

    for para in doc.paragraphs:
        if not para.text.strip():
            continue
        for run in para.runs:
            if not run.text.strip():
                continue
            if run.font.name and run.font.name != "Traditional Arabic":
                wrong_fonts.append(run.font.name)
            if run.font.size:
                pt = round(run.font.size.pt, 1)
                if pt not in allowed_sizes:
                    wrong_sizes.append(pt)

    assert len(wrong_fonts) == 0, f"تم استخدام خطوط غير معتمدة: {set(wrong_fonts)}. المطلوب فقط Traditional Arabic."
    assert len(wrong_sizes) == 0, f"تم استخدام أحجام خطوط مخالفة: {set(wrong_sizes)}. المسموح فقط: (18، 16، 14، 12)."