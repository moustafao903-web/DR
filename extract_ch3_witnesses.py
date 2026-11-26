import json
import re

with open('02_Text_and_Witnesses\\extracted_texts\\chapter_texts.json', encoding='utf-8') as f:
    data = json.load(f)

with open('02_Text_and_Witnesses\\extracted_texts\\witness_search_results.json', encoding='utf-8') as f:
    witnesses = json.load(f)

# استخراج فصول الكلاسات
ch3 = data['CH03_Political']['paragraphs']

print("=== CHAPTER CH03_Political: جميع الفقرات ===")
for p in ch3:
    t = p['text'].strip()
    if not t:
        continue
    # تحديد ما إذا كان بيتاً شعرياً (يحتوي على ... أو سطر منفصل)
    print(f"[{p['idx']}] {t[:200]}")
