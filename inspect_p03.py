import glob
import os
import openpyxl

p = r"F:\DR\G4_P03_TEXTUAL_ADMISSIBILITY"
out = r"F:\DR\p03_content_audit.txt"
lines = []

for f in sorted(glob.glob(p + r"\*.xlsx")):
    wb = openpyxl.load_workbook(f, data_only=True)
    lines.append("FILE " + os.path.basename(f))
    for ws in wb.worksheets:
        lines.append("SHEET " + ws.title)
        for row in ws.iter_rows(values_only=True):
            lines.append(repr(row))
    lines.append("")

(open(out, "w", encoding="utf-8")).write("\n".join(lines))
