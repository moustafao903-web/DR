import openpyxl
import sys

sys.stdout.reconfigure(encoding='utf-8')

xlsx_p = r"C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\سجل_حصر_الشواهد_الشعرية_للأطروحة.xlsx"
wb = openpyxl.load_workbook(xlsx_p, data_only=True)
ws = wb['حصر الشواهد الشعرية']

rows = list(ws.iter_rows(values_only=True))
header = rows[0]
data = rows[1:]

print(f"Total witnesses: {len(data)}")

# Distribution by chapter
chapters = {}
for r in data:
    ch = str(r[1]).strip()
    chapters[ch] = chapters.get(ch, 0) + 1

print("\nDistribution across chapters:")
for ch, cnt in chapters.items():
    print(f"  {ch}: {cnt} witnesses")

# Pick candidates across chapters
print("\nSample candidates across chapters:")
candidates = []
target_chapters = list(chapters.keys())

for target_ch in target_chapters:
    matches = [r for r in data if str(r[1]).strip() == target_ch]
    if matches:
        candidates.append(matches[0])
        if len(matches) > 1 and len(candidates) < 12:
            candidates.append(matches[len(matches)//2])

print(f"\nSelected {len(candidates[:12])} diverse candidates:")
for idx, c in enumerate(candidates[:12], 1):
    print(f"{idx}. ID: {c[0]} | Ch: {str(c[1])[:25]} | Verse: {str(c[3])[:45]} | Ref: {str(c[6])[:35]}")
