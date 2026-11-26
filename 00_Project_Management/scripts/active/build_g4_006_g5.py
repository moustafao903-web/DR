# G4-006 G5 Directory Creation

import os
from datetime import datetime

print("=== Creating G5 Directory Structure ===")

base = r'C:\Users\Ahmed Shamkh\OneDrive\Desktop\رسالة دكتوراه\النسخة العاملة المعتمدة - مرحلة الإقفال\MASTER_RESEARCH_PROJECT'
g5_dir = os.path.join(base, '07_G5_THESIS_ASSEMBLY_AND_PRINT')

# Create subdirectories
g5_subdirs = [
    '00_INTRO_AND_GENERAL_CONCLUSION',
    '01_INDEXES',
    '02_FINAL_EDITION',
    '03_PRINTER_READY',
    '04_FINAL_CHECK'
]

def write_requirements(filepath, description, deliverables):
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(f"""# G5 Requirements — {os.path.basename(os.path.dirname(filepath))}

**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Phase:** G5 — التجميع الإقفالي النهائي للأطروحة

## Description
{description}

## Dependencies
- G4-001: قاعدة الشواهد (301 سجل)
- G4-002: التحقيق النصي والتاريخي
- G4-003: تدقيق الحواشي والمراجع
- G4-004: التحليل الثقافي
- G4-005: حزم الأدلة الخاصة بالفصول

## Deliverables
{len(deliverables)} ملف(ملفات) مطلوبة

## Notes
- يجب إكمال جميع مخرجات G4 السابقة قبل بدء G5
- لا توجد بيانات أو نصوص وهمية مستخدمة
""")

for subdir in g5_subdirs:
    dir_path = os.path.join(g5_dir, subdir)
    os.makedirs(dir_path, exist_ok=True)
    
    if subdir == '00_INTRO_AND_GENERAL_CONCLUSION':
        desc = "هيكل الخاتمة العامة للأطروحة والنتائج والتوصيات (استخلاص النتائج الكبرى للأنساق الثقافية المحددة)"
        deliv = ["الخاتمة العامة.docx", "النتائج والتوصيات.docx", "الخلاصة العلمية.docx"]
        write_requirements(os.path.join(dir_path, 'G5_REQUIREMENTS.md'), desc, deliv)
    elif subdir == '01_INDEXES':
        desc = "الفهارس الفنية: فهرس الآيات، الأحاديث، الأعلام، المصادر والمراجع، والموضوعات"
        deliv = ["فهرس الموضوعات.docx", "فهرس الأجزاء.docx", "فهرس الأحاديث.docx", "فهرس الشخصيات.docx", "فهرس المراجع.docx"]
        write_requirements(os.path.join(dir_path, 'G5_REQUIREMENTS.md'), desc, deliv)
    elif subdir == '02_FINAL_EDITION':
        desc = "تجهيز نسخة إثبات للكشف عن الفصول قبل الطباعة"
        deliv = ["نسخة الإثبات.docx", "جدول المحتويات.md", "ملاحظات التحرير.docx"]
        write_requirements(os.path.join(dir_path, 'G5_REQUIREMENTS.md'), desc, deliv)
    elif subdir == '03_PRINTER_READY':
        desc = "إعداد نسخة جاهزة للطباعة بدار العلوم بدقة للمسافة والتنسيق"
        deliv = ["النسخة النهائية للطباعة.docx", "ملف الإعدادات الطباعية.docx", "قائمة الفهرس.docx"]
        write_requirements(os.path.join(dir_path, 'G5_REQUIREMENTS.md'), desc, deliv)
    elif subdir == '04_FINAL_CHECK':
        desc = "مراجعة نهائية نهائية وفتحات الإذن للنشر والطباعة"
        deliv = ["تقرير الفحص النهائي.docx", "استمارة الإذن للنشر.docx", "ملف الصحة النهائية.docx"]
        write_requirements(os.path.join(dir_path, 'G5_REQUIREMENTS.md'), desc, deliv)

# Create initial files for the main directories
# 00_INTRO_AND_GENERAL_CONCLUSION
with open(os.path.join(g5_dir, '00_INTRO_AND_GENERAL_CONCLUSION', 'خطة_PDF.docx'), 'w', encoding='utf-8') as f:
    pass

print(f"G5 directory created: {g5_dir}")
print(f"Subdirectories: {g5_subdirs}")
