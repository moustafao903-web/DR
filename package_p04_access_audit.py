from pathlib import Path
import csv
import zipfile
import openpyxl
import hashlib
from datetime import datetime

src = Path(r"F:\DR\G4_P03_TEXTUAL_ADMISSIBILITY")
audit_dir = Path(r"F:\DR\G4_P04_ACCESS_AUDIT")
extracted_dir = audit_dir / "extracted"
extracted_dir.mkdir(parents=True, exist_ok=True)

excel_names = [
    "P03_FULL_TEXTS_AND_SOURCE_PAGES.xlsx",
    "P03_CHRONOLOGY_AND_SOURCE_DEPENDENCY.xlsx",
    "P03_TEXTUAL_VARIANTS.xlsx",
    "P03_ATTRIBUTION_AND_ADMISSIBILITY.xlsx",
]

snippets = []

for name in excel_names:
    path = src / name
    wb = openpyxl.load_workbook(path, data_only=False)
    base = path.stem
    for ws in wb.worksheets:
        csv_path = extracted_dir / f"{base}__{ws.title}.csv"
        with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["__SHEET__", ws.title])
            writer.writerow(["__ROW__", *[f"Column_{i}" for i in range(1, ws.max_column + 1)]])
            for r in range(1, ws.max_row + 1):
                values = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
                writer.writerow([r, *values])

        with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))
        record_preview = [row for row in rows if len(row) > 1 and row[0] not in ("__SHEET__", "__ROW__")][:4]
        snippets.append(
            f"### {name} / ورقة `{ws.title}`\n"
            f"- الملف المستخرج: `{csv_path}`\n"
            f"- عناوين الأعمدة: "
            + " | ".join("" if v is None else str(v) for v in rows[2][1:])
            + "\n"
            f"- مقتطف الصفوف الأولية:\n"
            f"```csv\n"
            + "\n".join(",".join(str(v).replace("\n", " ") for v in row) for row in record_preview)
            + "\n```"
        )

audit_path = audit_dir / "G4_P04_ACCESS_AND_EXTRACTION_AUDIT.md"
audit_text = audit_path.read_text(encoding="utf-8")
section = "\n\n## مقتطفات فعلية من المحتوى المستخرج\n\n" + "\n\n".join(snippets) + "\n"
if "## مقتطفات فعلية من المحتوى المستخرج" not in audit_text:
    audit_text += section
audit_path.write_text(audit_text, encoding="utf-8")

zip_path = audit_dir / "G4_P04_ACCESS_AND_EXTRACTION_PACKAGE.zip"
if zip_path.exists():
    zip_path.unlink()

with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
    z.write(audit_path, arcname="G4_P04_ACCESS_AND_EXTRACTION_AUDIT.md")
    for p in sorted(extracted_dir.iterdir()):
        z.write(p, arcname="extracted/" + p.name)

print(zip_path)
