import json
from pathlib import Path
import openpyxl
from docx import Document

ROOT = Path(r"F:\DR")
FILES = [
    ROOT / "02_Text_and_Witnesses" / "POETRY_EVIDENCE_MASTER_V2.xlsx",
    ROOT / "02_Text_and_Witnesses" / "ATTRIBUTION_EVIDENCE_REGISTER.xlsx",
    ROOT / "G4_P01_INTEGRATED_SCIENTIFIC_PRODUCTION_PILOT" / "G4_P01_02_PILOT_EVIDENCE_AND_VERIFICATION.xlsx",
    ROOT / "03_Sources_and_References" / "APPROVED_LIBRARY_CANDIDATES.xlsx",
    ROOT / "03_Sources_and_References" / "CORE_RESEARCH_SOURCES.xlsx",
]

print("=== WORKBOOKS ===")
for file in FILES:
    print(f"\nFILE {file}")
    wb = openpyxl.load_workbook(file, data_only=True)
    print("SHEETS", wb.sheetnames)
    for ws in wb.worksheets:
        print(f"SHEET {ws.title} rows={ws.max_row} cols={ws.max_column}")
        rows = list(ws.values)
        for row in rows[:12]:
            print(row)

print("\n=== TARGET EVIDENCE ===")
for file in FILES:
    wb = openpyxl.load_workbook(file, data_only=True)
    for ws in wb.worksheets:
        for row in ws.iter_rows(values_only=True):
            text = " ".join("" if v is None else str(v) for v in row)
            if any(eid in text for eid in ("EVD-0089", "EVD-0091", "EVD-0092", "EVD-0095", "EVD-0110")):
                print(file.name, ws.title, row)

print("\n=== DOCX TARGET CONTEXT ===")
for file in (ROOT / "G4_P01_INTEGRATED_SCIENTIFIC_PRODUCTION_PILOT").glob("*.docx"):
    doc = Document(file)
    text = "\n".join(p.text for p in doc.paragraphs)
    if any(eid in text for eid in ("EVD-0089", "EVD-0091", "EVD-0092", "EVD-0095", "EVD-0110")):
        print("\nFILE", file)
        lines = text.splitlines()
        for i, line in enumerate(lines):
            if any(eid in line for eid in ("EVD-0089", "EVD-0091", "EVD-0092", "EVD-0095", "EVD-0110")):
                print("\n".join(lines[max(0, i-4):i+8]))
