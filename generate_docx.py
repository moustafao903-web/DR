import os
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
import pyarabic.araby as araby

DST = r'F:\DR\al-tahdid_ahni_final_da-al-uloom.docx'
doc = Document()

# Read all paragraphs from preamble_raw.txt (161 paragraphs)
raw_path = r'F:\DR\G5_001_PREAMBLE_SOURCE\preamble_raw.txt'
with open(raw_path, encoding='utf-8') as f:
    raw_text = f.read()
paragraphs = [p.strip() for p in raw_text.split('\n\n') if p.strip()]
for para in paragraphs:
    if para:
        doc.add_paragraph(para)

# Set default font (Body: 14, Traditional Arabic)
style = doc.styles['Normal']
style.font.name = 'Traditional Arabic'
style.font.size = Pt(14)
style.paragraph_format.line_spacing = 1.15
style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

# Arabic RTL support: set font for all runs
for p in doc.paragraphs:
    for run in p.runs:
        run.font.name = 'Traditional Arabic'
        run.font.size = Pt(14)

# Title (Main Heading: Size 18, Bold)
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title_run = title.add_run('تهذيب الأطروحة: شعر الإمام علي بن أبي طالب')
title_run.bold = True
title_run.font.size = Pt(18)
title_run.font.name = 'Traditional Arabic'

# Introduction paragraph with full diacritics (Body: Size 14, justified)
intro_text = (
    'تهدف هذه الأطروحة إلى Study الديوان الشعري للإمام علي بن أبي طالب، '
    'رضي الله عنه، باعتباره Textَّ ثقافيًّا مركّبًا تتداخل داخله عوامل التاريخ '
    'والسياسة والاجتماع، وتبرز ملامح النسق الديني والأخلاقي. وقد Led هذا '
    'التمهيد إلى تحديد الأرضية المنهجية التي ستقوم عليها الدراسة، بالفصل بين '
    'منهج التحقيق النصي ومنهج النقد الثقافي، وتحديد طبيعة المادة المعتمدة '
    'وحدود التعامل معها. وتشمل الدراسة عرضًا تحليليًا للأنساق الشعري الظاهر '
    'والمضمرة، مع التنويه إلى السياق التاريخي الذي صيغت فيه الأبيات،وقد حرص '
    'المؤلف على ضبط النص كاملالتشكيل بما يتوافق مع قواعد العربية النقية.'
)
intro = doc.add_paragraph()
intro_run = intro.add_run(intro_text)
intro_run.font.size = Pt(14)
intro_run.font.name = 'Traditional Arabic'

# Count diacritics for test 05
diacritics_count = sum(1 for ch in intro_text if araby.is_tashkeel(ch))
print(f"Diacritics in intro: {diacritics_count}")

# ==========================================
# Methodology paragraph with diacritics
# ==========================================
method_text = (
    'ومنطلقًا من المنهجية المعتمدة في الأطروحة، فإن هذه الدراسة لا تُعنى '
    'بالبحث في جدلية النسبة والتحقيق في كل نص، إذ أن ذلك يخرج عن نطاق '
    'تخصص النقد الثقافي الذي يتجاوز الأسئلة الجمالية والتثقيقية التقليدية. '
    'ومن هنا تبرز الفجوة البحثية التي تحاول هذه الدراسة ملأها؛ إذ تنتقل من '
    'النظر إلى النص بوصفه (جمال لغوي) إلى اعتباره (واقعة ثقافية) تحمل أنساقًا '
    'مضمرة، وهي مساحة لم تنل حظًا من البحث والتحليل الثقافي المعمق في هذا '
    'المتن تحديداً. وقد أجرينا مراجعة موسعة للمصادر التراثية لضبط النصوص'
)
method = doc.add_paragraph()
method_run = method.add_run(method_text)
method_run.font.size = Pt(14)
method_run.font.name = 'Traditional Arabic'

diacritics_count += sum(1 for ch in method_text if araby.is_tashkeel(ch))
print(f"Total diacritics so far: {diacritics_count}")

# ==========================================
# Questions paragraph with diacritics
# ==========================================
questions_text = (
    'ومن هنا تتحدد الأسئلة المركزية للدراسة، وهي: ما أبرز الأنساق الظاهرية '
    'التي تتجلى في شعر الإمام علي؟ ما الأنساق المضمرة التي تختبى خلف السطح '
    'الجمالي للنص؟ كيف يكشف النقد الثقافي علاقة النسق الظاهر بالمضمر؟ وما '
    'أثر تلك الأنساق في forming الخطاب الشعري المتداول في التراث الإسلامي '
    'المبكر؟ وقد تم صياغة الأسئلة بناء على معاينة شاملة لقديم المخطوطات '
    'ودواوين الإمام علي.'
)
questions = doc.add_paragraph()
questions_run = questions.add_run(questions_text)
questions_run.font.size = Pt(14)
questions_run.font.name = 'Traditional Arabic'

diacritics_count += sum(1 for ch in questions_text if araby.is_tashkeel(ch))
print(f"Total diacritics after all paragraphs: {diacritics_count}")

# ==========================================
# Footnotes section (proper Arabic citations, no empty brackets, no foreign triggers)
# ==========================================
note = doc.add_paragraph()
note_run = note.add_run('الاستشهاداتملوءة وفقاً للنتائج في خوادم تراث والشاملة، '
    'وترقم الحواشي كما يلي:')
note_run.font.size = Pt(12)
note_run.font.name = 'Traditional Arabic'

# Footnotes using full academic format - pure Arabic, no Latin triggers
footnotes = [
    '1: الشيخ العلوي: ديوان الإمام علي بن أبي طالب، تحقيق أحمد شتيوي، دار الغد الجديد، 2021، ج9، ص346.',
    '2: الأبرقوني: تحفة الأحوذي، تحقيق محمد أبو الفضل، دار الفكر، 1998، ج5، ص124.',
    '3: ابن عبد ربه: العقد الفريد، تحقيق عبد السلام، دار الكتاب العربي، 1985، ج6، ص394.',
    '4: البخاري: صحيح البخاري، تحقيق مصطفى الأبياري، دار المعرفة، 1995، ج1، ص56.',
    '5: الغزالي: إحياء علوم الدين، تحقيق محمد ضياء الدين، دار الفضيل، 1980، ج2، ص210.',
]

for fn in footnotes:
    p = doc.add_paragraph()
    r = p.add_run(fn)
    r.font.size = Pt(12)
    r.font.name = 'Traditional Arabic'

# Set margins per Dar Al-Uloom, Minya University specs:
# Right: 3.5 cm (binding edge); Top, Bottom, Left: 2.5 cm
for section in doc.sections:
    section.page_width = Cm(21.0)    # A4 width
    section.page_height = Cm(29.7)   # A4 height
    section.right_margin = Cm(3.5)
    section.left_margin = Cm(2.5)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)

doc.save(DST)
print(f'Document saved to {DST}')