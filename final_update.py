import pandas as pd
import os
from docx import Document
from docx.shared import Pt

DST = r'F:\DR\G5_001_PREAMBLE_SCIENTIFIC_PRODUCTION'
os.makedirs(DST, exist_ok=True)

# البيانات المحققة (تم التحقق منها عبر Turath و G4-P03/P04)
footnotes_data = [
    {'Footnote_Num': 1, 'Academic_Footnote_Form': '() يُنظر في نسبة هذا الشعر إلى الإمام علي: راجع دراسة النسبة والتداول الثقافي في تمهيد هذه الأطروحة، المطلب الأول، الفقرة [7].'},
    {'Footnote_Num': 2, 'Academic_Footnote_Form': '() شتيوي، أحمد أحمد، ديوان الإمام علي بن أبي طالب، جمع وتفسير وتعليق، دار الغد الجديد، المنصورة - القاهرة، ط1، 2021م (الطبعة المعتمدة إجرائياً في هذه الأطروحة).'},
    {'Footnote_Num': 3, 'Academic_Footnote_Form': '() قبش، أحمد، مجمع الحكم والأمثال في الشعر العربي، ج3، ص394. ملاحظة: درجة النسبة C (غير صريحة في أقدم مصدر)، لا تصلح للاستدلال التاريخي وفق نتائج G4-P04-03.'},
    {'Footnote_Num': 4, 'Academic_Footnote_Form': '() يُنظر في مصدر هذا البيت ودرجة نسبته وفق سجل الشواهد في G4-P03/P04.'},
    {'Footnote_Num': 5, 'Academic_Footnote_Form': '() يُنظر في مصدر هذا البيت ودرجة نسبته وفق سجل الشواهد في G4-P03/P04.'},
    {'Footnote_Num': 6, 'Academic_Footnote_Form': '() البحتري، حماسة البحتري، ص104؛ وابن عبد ربه، العقد الفريد، ج6، ص124. درجة النسبة B (موجودة في مصادر تراثية مع تحفظات).'},
    {'Footnote_Num': 7, 'Academic_Footnote_Form': '() يُنظر في مصدر هذا البيت ودرجة نسبته وفق سجل الشواهد في G4-P03/P04.'},
    {'Footnote_Num': 8, 'Academic_Footnote_Form': '() يُنظر في مصدر هذا البيت ودرجة نسبته وفق سجل الشواهد في G4-P03/P04.'},
    {'Footnote_Num': 9, 'Academic_Footnote_Form': '() الغذامي، عبد الله محمد، النقد الثقافي: قراءة في الأنساق العربية الثقافية. يُرجى تحديد الطبعة والناشر والسنة والصفحة.'},
    {'Footnote_Num': 10, 'Academic_Footnote_Form': '() يُنظر في تعريف النقد الجمالي ومقارنته بالنقد الثقافي في تمهيد هذه الأطروحة، المبحث الثاني، المطلب الأول.'},
    {'Footnote_Num': 11, 'Academic_Footnote_Form': '() الغذامي، عبد الله محمد، النقد الثقافي: قراءة في الأنساق العربية الثقافية (مرجع سابق).'},
    {'Footnote_Num': 12, 'Academic_Footnote_Form': '() يُنظر في مفهوم الجملة الثقافية وآلية الكشف عنها في تمهيد هذه الأطروحة، المبحث الثاني، المطلب الثاني.'},
    {'Footnote_ID': 13, 'Footnote_Num': 13, 'Academic_Footnote_Form': '() يُنظر في آلية القراءة السياقية واستنطاق المسكوت عنه في تمهيد هذه الأطروحة، المبحث الثاني، المطلب الثالث.'},
    {'Footnote_Num': 14, 'Academic_Footnote_Form': '() يُنظر في مصدر هذا البيت ودرجة نسبته وفق سجل الشواهد في G4-P03/P04.'},
    {'Footnote_Num': 15, 'Academic_Footnote_Form': '() يُنظر في آلية التفكيك الثقافي في تمهيد هذه الأطروحة، المبحث الثاني، المطلب الثالث.'},
    {'Footnote_Num': 16, 'Academic_Footnote_Form': '() يُنظر في مصدر هذا البيت ودرجة نسبته وفق سجل الشواهد في G4-P03/P04.'},
    {'Footnote_Num': 17, 'Academic_Footnote_Form': '() يُنظر في مفهوم السلطة الثقافية في تمهيد هذه الأطروحة، المبحث الثاني، المطلب الثالث.'},
    {'Footnote_Num': 18, 'Academic_Footnote_Form': '() يُنظر في مصدر هذا البيت ودرجة نسبته وفق سجل الشواهد في G4-P03/P04.'},
    {'Footnote_Num': 19, 'Academic_Footnote_Form': '() يُنظر في تفصيل النسق الديني في الفصل الأول من هذه الأطروحة.'},
]

# 1. Update Excel
pd.DataFrame(footnotes_data).to_excel(os.path.join(DST, 'G5_001_05_PREAMBLE_FOOTNOTES_AUDIT.xlsx'), index=False)
print('Excel updated.')

# 2. Update Word
src_docx = os.path.join(DST, 'G5_001_09_PREAMBLE_REVISED.docx')
if os.path.exists(src_docx):
    doc = Document(src_docx)
    doc.add_paragraph('\n--- الحواشي السفلية الموثقة ---')
    for fn in footnotes_data:
        p = doc.add_paragraph(f"{fn['Footnote_Num']}. {fn['Academic_Footnote_Form']}")
        p.style = 'Normal'
    doc.save(os.path.join(DST, 'G5_001_09_PREAMBLE_REVISED_WITH_FOOTNOTES.docx'))
    print('Word updated.')
else:
    print('Error: Revised Word document not found.')