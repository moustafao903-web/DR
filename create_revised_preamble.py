from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

# Load original document
src = r'F:\DR\01_Thesis\MASTER_THESIS_COMPLETE_DRAFT.docx'
doc = Document(src)

# Create new document for revised preamble
revised = Document()

# Set style for Arabic text
style = revised.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(14)

# Add title
title = revised.add_paragraph()
title_run = title.add_run('التمهيد (النسخة المنقحة)')
title_run.bold = True
title_run.font.size = Pt(16)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Add subtitle
subtitle = revised.add_paragraph()
subtitle_run = subtitle.add_run('مراجعة علمية وتوثيقية بناءً على نتائج G4-P04-03')
subtitle_run.italic = True
subtitle_run.font.size = Pt(12)

# Copy preamble paragraphs (0-160) with modifications
for i in range(0, 161):
    if i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        text = p.text.strip()
        if text:
            new_p = revised.add_paragraph()
            new_run = new_p.add_run(text)
            new_run.font.size = Pt(14)
            
            # Add footnote markers for empty citations
            if '()' in text:
                note = revised.add_paragraph()
                note_run = note.add_run(f'[ملاحظة: يتطلب توثيق مصدر لهذه الفقرة - الفقرة [{i}]')
                note_run.italic = True
                note_run.font.size = Pt(10)
                note_run.font.color.rgb = RGBColor(0x8B, 0x00, 0x00)  # Dark red

# Add section for specific modifications
mod_section = revised.add_paragraph()
mod_run = mod_section.add_run('التعديلات المقترحة بناءً على مراجعة G4-P04-03:')
mod_run.bold = True
mod_run.font.size = Pt(14)

modifications = [
    '1. إضافة توثيق لجميع الاستشهادات الفارغة (27 استشهاد) وفق منهجية G4-P04-03.',
    '2. إضافة تنبيه للشاهد P03-T04 (الفقرة [118]): الدرجة C - لا تصلح للاستدلال التاريخي، تصلح للدراسة الثقافية فقط.',
    '3. توثيق طبعة شتيوي 2021م برقم الصفحة والمجلد إن وجد.',
    '4. توضيح أن الديوان الأساسي (شتيوي) هو مرجع لجمع النصوص ولا يثبت النسبة التاريخية تلقائياً.',
    '5. فصل بين وجود النص وصحة النسبة وصلاحية الاستدلال التاريخي.',
]

for mod in modifications:
    mod_p = revised.add_paragraph()
    mod_run = mod_p.add_run(mod)
    mod_run.font.size = Pt(12)

# Save revised document
output_path = r'F:\DR\G5_001_PREAMBLE_SCIENTIFIC_PRODUCTION\G5_001_09_PREAMBLE_REVISED.docx'
revised.save(output_path)
print(f'Revised preamble saved to: {output_path}')
print(f'Total paragraphs in revised: {len(revised.paragraphs)}')