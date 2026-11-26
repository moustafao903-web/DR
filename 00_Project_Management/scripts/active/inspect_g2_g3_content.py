import os
import sys
import docx
import openpyxl

sys.stdout.reconfigure(encoding='utf-8')

def read_docx(fp):
    try:
        doc = docx.Document(fp)
        text = "\n".join([p.text.strip() for p in doc.paragraphs if p.text.strip()])
        tables_data = []
        for t in doc.tables:
            for r in t.rows:
                row_vals = [c.text.strip().replace('\n', ' ') for c in r.cells]
                tables_data.append(" | ".join(row_vals[:6]))
        return {
            "paras": len(doc.paragraphs),
            "words": len(text.split()),
            "text_preview": text[:500],
            "tables_rows": len(tables_data),
            "table_preview": tables_data[:5]
        }
    except Exception as e:
        return {"error": str(e)}

def read_xlsx(fp):
    try:
        wb = openpyxl.load_workbook(fp, data_only=True)
        sheets = {}
        for s in wb.sheetnames:
            ws = wb[s]
            rows = []
            for r in ws.iter_rows(values_only=True):
                if any(r):
                    rows.append([str(c)[:40] if c is not None else "" for c in r[:8]])
            sheets[s] = {
                "rows_count": len(rows),
                "preview": rows[:5]
            }
        return {"sheets": sheets}
    except Exception as e:
        return {"error": str(e)}

print("=== INSPECTING G2-002 OUTPUTS ===")
g2_002_dir = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتورahs\MASTER_RESEARCH_PROJECT\04_G2_COMPARATIVE_STUDIES\03_G2_002_DIRECT_STUDIES_ANALYSIS"
for f in os.listdir(g2_002_dir):
    fp = os.path.join(g2_002_dir, f)
    print(f"\n--- {f} ({os.path.getsize(fp)} bytes) ---")
    if f.endswith('.docx'):
        res = read_docx(fp)
        print("  Docx:", res)
    elif f.endswith('.xlsx'):
        res = read_xlsx(fp)
        print("  Xlsx:", res)

print("\n=== INSPECTING G3-001 OUTPUTS ===")
g3_dir = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتورahs\MASTER_RESEARCH_PROJECT\05_G3_METHODOLOGY_DESIGN\01_G3_001_EXECUTION"
for f in os.listdir(g3_dir):
    fp = os.path.join(g3_dir, f)
    print(f"\n--- {f} ({os.path.getsize(fp)} bytes) ---")
    if f.endswith('.docx'):
        res = read_docx(fp)
        print("  Docx:", res)
    elif f.endswith('.xlsx'):
        res = read_xlsx(fp)
        print("  Xlsx:", res)
    elif f.endswith('.md') or f.endswith('.txt'):
        with open(fp, 'r', encoding='utf-8', errors='ignore') as mf:
            content = mf.read()
            print("  Text length:", len(content))
            print("  Preview:\n", content[:600])
