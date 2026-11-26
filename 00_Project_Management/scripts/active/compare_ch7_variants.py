import docx
import sys

sys.stdout.reconfigure(encoding='utf-8')

f1 = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\08_الفصل_السابع_المخيال_الرمزي_واستدعاء_النموذج_الأعلى.docx"
f2 = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\الباب الثاني الفصل السابع.docx"
f3 = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\الباب الثاني الفصل السابع7  .docx"

def check(p, name):
    d = docx.Document(p)
    paras = [p.text.strip() for p in d.paragraphs if p.text.strip()]
    text = " ".join(paras)
    print(f"\n{name}:")
    print(f"  Paragraphs: {len(paras)}, Words: {len(text.split())}")
    print(f"  First 3 paras: {paras[:3]}")
    print(f"  Last 2 paras: {paras[-2:]}")

check(f1, "08_الفصل_السابع")
check(f2, "الباب الثاني الفصل السابع (داخل النسخة العاملة)")
check(f3, "الباب الثاني الفصل السابع7 (في الجذر)")
