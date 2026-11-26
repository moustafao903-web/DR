import json

path = r'f:\DR\02_Text_and_Witnesses\extracted_texts\chapter_texts.json'
with open(path, encoding='utf-8') as f:
    data = json.load(f)

for key, value in data.items():
    n = len(value.get('paragraphs', []))
    print(key, '->', n, 'paragraphs')
