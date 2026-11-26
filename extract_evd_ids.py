import json, re

path = r'f:\DR\02_Text_and_Witnesses\extracted_texts\chapter_texts.json'
with open(path, encoding='utf-8') as f:
    data = json.load(f)

ids = set()
for key, value in data.items():
    for p in value.get('paragraphs', []):
        txt = p.get('text', '')
        matches = re.findall(r'EVD-\d+', txt)
        ids.update(matches)
print(sorted(ids))
