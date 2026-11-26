import os
import sys
import hashlib
import docx

sys.stdout.reconfigure(encoding='utf-8')

ch_dir = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال"

files = [
    "01_التمهيد_التوثيقي_والمنهجي.docx",
    "02_الفصل_الأول_النسق_الديني.docx",
    "03_الفصل_الثاني_النسق_الاجتماعي_والأخلاقي.docx",
    "04_الفصل_الثالث_النسق_السياسي.docx",
    "05_الفصل_الرابع_النسق_الاقتصادي.docx",
    "06_الفصل_الخامس_النسق_القبلي_المضمر.docx",
    "07_الفصل_السادس_النسق_الذكوري_وتمثلات_السلطة.docx",
    "08_الفصل_السابع_المخيال_الرمزي_واستدعاء_النموذج_الأعلى.docx",
    "الباب الثاني الفصل السابع.docx"
]

def get_sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest().upper()

print("=== CHAPTER FILES IN INSPECTION ===")
for fn in files:
    fp = os.path.join(ch_dir, fn)
    if os.path.exists(fp):
        sz = os.path.getsize(fp)
        sha = get_sha(fp)
        try:
            d = docx.Document(fp)
            first_few = [p.text.strip() for p in d.paragraphs[:10] if p.text.strip()]
            print(f"\nFILE: {fn}")
            print(f"  Size: {sz} bytes, SHA: {sha[:16]}..., Paras: {len(d.paragraphs)}")
            print(f"  First lines: {first_few[:3]}")
        except Exception as e:
            print(f"\nFILE: {fn} (Error reading docx: {e})")
    else:
        print(f"\nFILE: {fn} - NOT FOUND")
