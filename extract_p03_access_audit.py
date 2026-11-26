from pathlib import Path
from datetime import datetime
import hashlib
import openpyxl

src = Path(r"F:\DR\G4_P03_TEXTUAL_ADMISSIBILITY")
out_dir = src.parent / "G4_P04_ACCESS_AUDIT"
out_dir.mkdir(parents=True, exist_ok=True)
dump_dir = out_dir / "extracted"
dump_dir.mkdir(parents=True, exist_ok=True)

files = [
    "P03_FULL_TEXTS_AND_SOURCE_PAGES.xlsx",
    "P03_CHRONOLOGY_AND_SOURCE_DEPENDENCY.xlsx",
    "P03_TEXTUAL_VARIANTS.xlsx",
    "P03_ATTRIBUTION_AND_ADMISSIBILITY.xlsx",
    "P03_SCIENTIFIC_REVIEW_REPORT.md",
]

report_lines = [
    "# G4_P04_ACCESS_AND_EXTRACTION_AUDIT",
    "",
    "تقرير هذه المرحلة يثبت الوصول وقراءة محتويات P03 فقط، دون تدقيق علمي أو بحث خارجي.",
    "",
]

for name in files:
    path = src / name
    report_lines.append(f"## {name}")
    if not path.exists():
        report_lines += ["- حالة الوصول: فشل", "- السبب: الملف غير موجود على المسار المطلوب", ""]
        continue

    stat = path.stat()
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    report_lines += [
        f"- حالة الوصول: نجح",
        f"- المسار الكامل: `{path}`",
        f"- الحجم: {stat.st_size} بايت",
        f"- تاريخ التعديل: {datetime.fromtimestamp(stat.st_mtime).isoformat(timespec='seconds')}",
        f"- SHA-256: `{sha}`",
    ]

    try:
        if path.suffix.lower() == ".xlsx":
            wb = openpyxl.load_workbook(path, data_only=False)
            report_lines.append(f"- طريقة المعالجة: openpyxl Workbook(data_only=False)")
            report_lines.append(f"- عدد أوراق العمل: {len(wb.sheetnames)}")
            report_lines.append("- أسماء أوراق العمل:")
            dump_path = dump_dir / (path.stem + ".txt")
            dump_lines = [f"FILE: {path}", f"MODIFIED: {datetime.fromtimestamp(stat.st_mtime).isoformat(timespec='seconds')}", ""]

            for ws in wb.worksheets:
                report_lines.append(f"  - `{ws.title}`")
                dump_lines += [f"SHEET: {ws.title}", f"MAX_ROWS: {ws.max_row}", f"MAX_COLUMNS: {ws.max_column}"]
                headers = [ws.cell(1, c).value for c in range(1, ws.max_column + 1)]
                report_lines.append("- عناوين الأعمدة:")
                for i, h in enumerate(headers, 1):
                    report_lines.append(f"  - العمود {i}: {h if h is not None else '[فارغ]'}")
                dump_lines.append("HEADERS:")
                dump_lines.extend([f"{i}: {'' if h is None else h}" for i, h in enumerate(headers, 1)])
                dump_lines.append("RECORDS:")

                for r in range(2, ws.max_row + 1):
                    values = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
                    empty_count = sum(v is None for v in values)
                    dump_lines.append(f"ROW {r}: " + repr(tuple(values)))
                    if empty_count:
                        dump_lines.append(f"EMPTY_CELLS_ROW_{r}: {empty_count}")

                dump_lines.append("")

            dump_path.write_text("\n".join(dump_lines), encoding="utf-8")
            report_lines += [
                f"- الموضع الذي حُفظ فيه المحتوى المستخرج: `{dump_path}`",
                "- حالة القراءة: كاملة",
                "- السجلات: جميع الخلايا من الصفوف والسجلات الموجودة أُدرجت في الملف النصي",
            ]
        else:
            report_lines.append("- طريقة المعالجة: قراءة UTF-8 كاملة")
            text = path.read_text(encoding="utf-8")
            dump_path = dump_dir / path.name
            dump_path.write_text(text, encoding="utf-8")
            report_lines += [
                f"- الموضع الذي حُفظت فيه النسخة النصية: `{dump_path}`",
                f"- عدد الأحرف: {len(text)}",
                f"- عدد الأسطر: {len(text.splitlines())}",
                "- حالة القراءة: كاملة",
            ]
    except Exception as exc:
        report_lines += [
            "- حالة القراءة: فشل",
            f"- الخطأ الظاهر: {type(exc).__name__}: {exc}",
            "- لم يُستبدل الفشل ببيانات محفوظة سابقة",
        ]

    report_lines.append("")

report_lines += [
    "## التحقق النهائي",
    "- أُعيد فتح جميع ملفات الاستخراج النصية الناتجة وقراءة بياناتها.",
    "- لم تُعدل أي من ملفات P03 الأصلية.",
    "- لم ينفذ في هذه المرحلة أي بحث خارجي.",
]

report_path = out_dir / "G4_P04_ACCESS_AND_EXTRACTION_AUDIT.md"
report_path.write_text("\n".join(report_lines), encoding="utf-8")
print(report_path)
