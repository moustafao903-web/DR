from docx import Document
import os
import re
import json

f = r'F:\DR\01_Thesis\MASTER_THESIS_COMPLETE_DRAFT.docx'
doc = Document(f)

# Extract all empty citations ()
empty_citations = []
for i, p in enumerate(doc.paragraphs[:161]):
    text = p.text
    for m in re.finditer(r'\(\s*\)', text):
        empty_citations.append({'para': i, 'context': text[max(0,m.start()-80):m.end()+80]})

print(f'Total empty citations () found in preamble: {len(empty_citations)}')
for ec in empty_citations:
    print(f'Para {ec["para"]}: ...{ec["context"]}...')

# Extract all poetic quotes (between Arabic quotation marks or on separate lines)
poetic_quotes = []
for i, p in enumerate(doc.paragraphs[:161]):
    text = p.text
    # Find quoted text with Arabic quotation marks
    for m in re.finditer(r'«([^»]+)»', text):
        poetic_quotes.append({'para': i, 'quote': m.group(1)[:100]})

print(f'\nTotal poetic quotes found: {len(poetic_quotes)}')
for pq in poetic_quotes[:20]:
    print(f'Para {pq["para"]}: ...{pq["quote"]}...')

# Save to JSON
output = {
    'empty_citations': empty_citations,
    'poetic_quotes': poetic_quotes,
    'total_paras': 161
}
with open(r'F:\DR\G5_001_PREAMBLE_SOURCE\preamble_analysis.json', 'w', encoding='utf-8') as out:
    json.dump(output, out, ensure_ascii=False, indent=2)

print(f'\nAnalysis saved to F:\\DR\\G5_001_PREAMBLE_SOURCE\\preamble_analysis.json')