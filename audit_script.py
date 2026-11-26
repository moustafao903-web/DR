import os, hashlib, datetime, openpyxl, pandas as pd
from openpyxl.utils import get_column_letter

SRC = r'F:\DR\G4_P03_TEXTUAL_ADMISSIBILITY'
DST = r'F:\DR\G4_P04_ACCESS_AUDIT\v20261125_01'
os.makedirs(DST, exist_ok=True)

FILES = ['P03_FULL_TEXTS_AND_SOURCE_PAGES.xlsx', 'P03_CHRONOLOGY_AND_SOURCE_DEPENDENCY.xlsx', 'P03_TEXTUAL_VARIANTS.xlsx', 'P03_ATTRIBUTION_AND_ADMISSIBILITY.xlsx', 'P03_SCIENTIFIC_REVIEW_REPORT.md']

# Inventory & Hashes
inv = []
hashes = {}
for f in FILES:
    fp = os.path.join(SRC, f)
    if not os.path.exists(fp):
        inv.append({'file': f, 'status': 'NOT FOUND'})
        continue
    h = hashlib.sha256(open(fp, 'rb').read()).hexdigest()
    hashes[f] = h
    stat = os.stat(fp)
    inv.append({'file': f, 'size': stat.st_size, 'mtime': datetime.datetime.fromtimestamp(stat.st_mtime).isoformat(), 'sha256': h, 'status': 'ACCESSIBLE'})

pd.DataFrame(inv).to_csv(os.path.join(DST, 'G4_P04_01_FILE_INVENTORY.csv'), index=False)

# Excel processing
xl_files = [f for f in FILES if f.endswith('.xlsx')]
struct_audit = []
writer = pd.ExcelWriter(os.path.join(DST, 'G4_P04_03_FULL_TEXT_EXTRACTION.xlsx'), engine='openpyxl')

for f in xl_files:
    wb = openpyxl.load_workbook(os.path.join(SRC, f), data_only=True)
    for sn in wb.sheetnames:
        ws = wb[sn]
        struct_audit.append({'file': f, 'sheet': sn, 'rows': ws.max_row, 'cols': ws.max_column})
        data = pd.DataFrame(ws.values)
        data.to_excel(writer, sheet_name=f[:3] + '_' + sn[:25], index=False, header=False)
writer.close()
pd.DataFrame(struct_audit).to_excel(os.path.join(DST, 'G4_P04_02_EXCEL_STRUCTURE_AUDIT.xlsx'), index=False)

# MD processing
md_f = os.path.join(SRC, 'P03_SCIENTIFIC_REVIEW_REPORT.md')
if os.path.exists(md_f):
    content = open(md_f, 'r', encoding='utf-8').read()
    open(os.path.join(DST, 'G4_P04_04_MARKDOWN_FULL_EXTRACTION.md'), 'w', encoding='utf-8').write(content)

# Final Report
with open(os.path.join(DST, 'G4_P04_ACCESS_AND_EXTRACTION_AUDIT.md'), 'w', encoding='utf-8') as f:
    f.write('# G4-P04 Audit Report\n\n')
    f.write(f'Execution Time: {datetime.datetime.now()}\n')
    f.write('Files processed: ' + ', '.join(FILES))
