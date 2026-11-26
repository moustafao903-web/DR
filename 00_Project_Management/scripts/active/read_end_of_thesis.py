import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

ref_file = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\الخطة والاطروحه كامله.docx"
doc = docx.Document(ref_file)

print(f"Total paragraphs: {len(doc.paragraphs)}")
for i in range(max(0, len(doc.paragraphs) - 50), len(doc.paragraphs)):
    t = doc.paragraphs[i].text.strip()
    if t:
        print(f"P{i}: {t[:120]}")
