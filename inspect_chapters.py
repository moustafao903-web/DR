import json
with open('02_Text_and_Witnesses\\extracted_texts\\chapter_texts.json', encoding='utf-8') as f:
    data = json.load(f)
for key in ['CH03_Political','CH04_Economic','CH05_Tribal','CH06_Gender-Power','CH07_Symbolic']:
    print('='*70)
    print('CHAPTER:', key)
    print('='*70)
    for p in data[key]['paragraphs'][:20]:
        t = p['text']
        print(f"[{p['idx']}] {t[:150]}")
    print()
