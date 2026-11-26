import os
import sys
import docx

sys.stdout.reconfigure(encoding='utf-8')

f_ch8 = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\مسودة الفصل 8.docx"
f_ref8 = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\مراجع الفصل 8.docx"

def check(p, name):
    if not os.path.exists(p):
        print(f"{name}: NOT FOUND")
        return
    d = docx.Document(p)
    paras = [p.text.strip() for p in d.paragraphs if p.text.strip()]
    text = " ".join(paras)
    print(f"\n{name}:")
    print(f"  Paragraphs: {len(paras)}, Words: {len(text.split())}")
    print(f"  First 4 paras: {paras[:4]}")
    print(f"  Last 3 paras: {paras[-3:]}")

check(f_ch8, "مسودة الفصل 8")
check(f_ref8, "مراجع الفصل 8")
