import os
import sys
import hashlib
import docx

sys.stdout.reconfigure(encoding='utf-8')

ref_file = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\الخطة والاطروحه كامله.docx"
draft_file = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_THESIS_COMPLETE_DRAFT.docx"

def get_sha256(filepath):
    h = hashlib.sha256()
    with open(filepath, 'rb') as f:
        while chunk := f.read(65536):
            h.update(chunk)
    return h.hexdigest().upper()

def inspect_docx(filepath):
    print("=" * 60)
    print(f"File: {filepath}")
    exists = os.path.exists(filepath)
    print(f"Exists: {exists}")
    if not exists:
        return
    size = os.path.getsize(filepath)
    sha = get_sha256(filepath)
    print(f"Size: {size} bytes")
    print(f"SHA-256: {sha}")
    
    doc = docx.Document(filepath)
    paras = doc.paragraphs
    print(f"Total paragraphs: {len(paras)}")
    
    headings = []
    total_words = 0
    for p in paras:
        text = p.text.strip()
        if not text:
            continue
        words = len(text.split())
        total_words += words
        if p.style.name.startswith('Heading') or any(k in text for k in ['الباب', 'الفصل', 'تمهيد', 'التمهيد', 'المبحث', 'خطة البحث', 'مقدمة']):
            if len(text) < 120:
                headings.append((p.style.name, text))
                
    print(f"Approx word count: {total_words}")
    print(f"Found {len(headings)} candidate structural headings:")
    for style, text in headings[:40]:
        print(f"   [{style}] {text}")

print("=== COMPARING THE TWO CANDIDATE REFERENCE FILES ===")
inspect_docx(ref_file)
inspect_docx(draft_file)
