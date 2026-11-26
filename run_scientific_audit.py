# -*- coding: utf-8 -*-
import os, json
import pandas as pd
import openpyxl

SRC_DIR = r"F:\DR\G4_P03_TEXTUAL_ADMISSIBILITY"
OUT_DIR = r"F:\DR\G4_P04_SCIENTIFIC_AUDIT\v20261125_01"
os.makedirs(OUT_DIR, exist_ok=True)

TARGET_FILES = [
    "P03_FULL_TEXTS_AND_SOURCE_PAGES.xlsx",
    "P03_CHRONOLOGY_AND_SOURCE_DEPENDENCY.xlsx",
    "P03_TEXTUAL_VARIANTS.xlsx",
    "P03_ATTRIBUTION_AND_ADMISSIBILITY.xlsx"
]

audit_summary = []

for filename in TARGET_FILES:
    filepath = os.path.join(SRC_DIR, filename)
    wb = openpyxl.load_workbook(filepath, data_only=True)
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        # Get headers (first row)
        headers = [str(ws.cell(row=1, column=c).value) for c in range(1, ws.max_column + 1)]
        audit_summary.append({
            "File": filename,
            "Sheet": sheet_name,
            "Rows": ws.max_row,
            "Columns": ws.max_column,
            "Headers": ", ".join(headers)
        })
    wb.close()

df_audit = pd.DataFrame(audit_summary)
df_audit.to_csv(os.path.join(OUT_DIR, "G4_P04_02_STRUCTURE_AUDIT.csv"), index=False, encoding="utf-8-sig")
print("Structure Audit Complete.")
