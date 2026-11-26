import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

fp = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT\03_G1_DIAGNOSIS\03_G1_002_RECONCILIATION\G1_002R_03_CHAPTER_EIGHT_COMPLETENESS_AUDIT.docx"

try:
    doc = docx.Document(fp)
    print("Paras:", len(doc.paragraphs))
    for p in doc.paragraphs[:30]:
        t = p.text.strip()
        if t:
            print("  ", t[:100])
except Exception as e:
    print(f"Error reading docx: {e}")
    with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
        print("Raw text:\n", f.read()[:1000])
