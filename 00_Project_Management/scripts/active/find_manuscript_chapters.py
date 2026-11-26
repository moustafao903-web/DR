import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

ref_file = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\الخطة والاطروحه كامله.docx"
doc = docx.Document(ref_file)

print(f"Total paragraphs in reference docx: {len(doc.paragraphs)}")

# Find all occurrences of chapters/doors
chapters_found = []
for idx, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if not t:
        continue
    # check for chapter headers
    if any(k in t for k in ['الباب الأول', 'الباب الثاني', 'الفصل الأول', 'الفصل الثاني', 'الفصل الثالث', 'الفصل الرابع', 'الفصل الخامس', 'الفصل السادس', 'الفصل السابع', 'الفصل الثامن', 'الخاتمة']):
        if len(t) < 150:
            chapters_found.append((idx, t))

print("=== CHAPTER HEADERS IN ACTUAL MANUSCRIPT ===")
for idx, t in chapters_found:
    print(f"P{idx}: {t}")
