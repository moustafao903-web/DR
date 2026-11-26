from docx import Document
import os

# Extract preamble from MASTER_THESIS_COMPLETE_DRAFT.docx
f = r'F:\DR\01_Thesis\MASTER_THESIS_COMPLETE_DRAFT.docx'
doc = Document(f)

# Preamble appears to be paragraphs 0-160 based on heading analysis
start = 0
end = 161  # paragraph 161 starts "تمهيد" which is chapter-specific

output_path = r'F:\DR\G5_001_PREAMBLE_SOURCE\preamble_raw.txt'
os.makedirs(os.path.dirname(output_path), exist_ok=True)

with open(output_path, 'w', encoding='utf-8') as out:
    out.write(f"# حاشية: تم استخراج التمهيد من ملف {os.path.basename(f)}\n")
    out.write(f"# النطاقات: الفقرات {start} إلى {end-1}\n\n")
    for i in range(start, min(end, len(doc.paragraphs))):
        p = doc.paragraphs[i]
        if p.text.strip():
            out.write(f"[{i}] {p.text}\n")

print(f"Extracted {end-start} paragraphs to {output_path}")
print("First 5 paragraphs:")
for i in range(min(5, end-start)):
    print(f"[{start+i}]: {doc.paragraphs[start+i].text[:200]}")
print("...")
print("Last 5 paragraphs:")
for i in range(max(0, end-5), end):
    if i < len(doc.paragraphs):
        print(f"[{i}]: {doc.paragraphs[i].text[:200]}")