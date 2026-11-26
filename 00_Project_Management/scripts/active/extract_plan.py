import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

ref_file = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\الخطة والاطروحه كامله.docx"
doc = docx.Document(ref_file)

plan_started = False
plan_lines = []

for i, p in enumerate(doc.paragraphs[:150]):
    text = p.text.strip()
    if "خطة البحث" in text:
        plan_started = True
    if plan_started:
        if text:
            plan_lines.append(f"P{i}: {text}")
        if "المبحث الأول" in text and i > 40 and "التمهيد" not in text:
            pass

print("=== PLAN TEXT FROM REFERENCE THESIS ===")
for l in plan_lines[:60]:
    print(l)
