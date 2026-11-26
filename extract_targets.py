import openpyxl
from pathlib import Path

out = Path(r"F:\DR\target_evidence.txt")
lines = []
file = Path(r"F:\DR\G4_P01_INTEGRATED_SCIENTIFIC_PRODUCTION_PILOT\G4_P01_02_PILOT_EVIDENCE_AND_VERIFICATION.xlsx")
wb = openpyxl.load_workbook(file, data_only=True)
for ws in wb.worksheets:
    for row in ws.iter_rows(values_only=True):
        text = " ".join("" if v is None else str(v) for v in row)
        if any(eid in text for eid in ("EVD-0089", "EVD-0091", "EVD-0092", "EVD-0095", "EVD-0110")):
            lines.append(repr(row))

file = Path(r"F:\DR\02_Text_and_Witnesses\POETRY_EVIDENCE_MASTER_V2.xlsx")
wb = openpyxl.load_workbook(file, data_only=True)
for ws in wb.worksheets:
    for row in ws.iter_rows(values_only=True):
        text = " ".join("" if v is None else str(v) for v in row)
        if any(eid in text for eid in ("EVD-0089", "EVD-0091", "EVD-0092", "EVD-0095", "EVD-0110")):
            lines.append(repr(row))

out.write_text("\n".join(lines), encoding="utf-8")
