import sqlite3
import os

master_path = r'F:\shamela\database\master.db'
conn = sqlite3.connect(master_path)
cursor = conn.cursor()

# Keywords related to the dissertation (Cultural Critique, Imam Ali Poetry, Religious/Social/Political/Economic/Tribal/Gender/Symbolic registers)
keywords = [
    'علي', 'ديوان', 'شعر', 'شاعر', 'شعراء', 'قصيدة', 'أشعار', 'نسق', 'ثقاف', 
    'نقد', 'نهج', 'بلاغة', 'حكمة', 'خطبة', 'خطب', 'ديني', 'عقيدة', 'توحيد', 
    'اجتماع', 'أخلاق', 'سياسة', 'سلطة', 'اقتصاد', 'مال', 'قبلي', 'قبيلة', 
    'ذكوري', 'مرأة', 'فاطمة', 'رمز', 'مخيال', 'تمثيل', 'تاريخ', 'تفسير', 'حديث'
]

matched_books = set()

for kw in keywords:
    cursor.execute("SELECT book_id, book_name, authors FROM book WHERE book_name LIKE ? OR authors LIKE ?;", (f'%{kw}%', f'%{kw}%'))
    for row in cursor.fetchall():
        matched_books.add(row)

print(f"Total unique matching books found in Shamela: {len(matched_books)}")

output_path = r'04_DATA_REGISTERS\SHAMELA_DISSERTATION_RELEVANT_BOOKS.md'
with open(output_path, 'w', encoding='utf-8') as out:
    out.write('# دليل الكتب والمراجع المرتبطة بموضوع الأطروحة (المستخرجة من المكتبة الشاملة)\n\n')
    out.write(f'إجمالي الكتب والمراجع ذات الصلة المستخرجة: **{len(matched_books)}** كتاباً ومجعاً.\n\n')
    out.write('| رقم الكتاب في الشاملة (ID) | عنوان الكتاب | المؤلف / المحقق |\n')
    out.write('|---|---|---|\n')
    
    for book_id, book_name, authors in sorted(matched_books, key=lambda x: x[0]):
        auth_str = authors if authors else 'غير مصرح به'
        out.write(f'| {book_id} | {book_name} | {auth_str} |\n')

print(f"Report successfully saved to {output_path}")
conn.close()
