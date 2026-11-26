import sqlite3

master_path = r'F:\shamela\database\master.db'
conn = sqlite3.connect(master_path)
cursor = conn.cursor()

print("--- كتب تحتوي على (ثقاف) ---")
cursor.execute("SELECT book_id, book_name FROM book WHERE book_name LIKE '%ثقاف%';")
for r in cursor.fetchall():
    print(r)

print("\n--- كتب تحتوي على (نقد) ---")
cursor.execute("SELECT book_id, book_name FROM book WHERE book_name LIKE '%نقد%' LIMIT 15;")
for r in cursor.fetchall():
    print(r)

print("\n--- كتب تحتوي على (شعر) ---")
cursor.execute("SELECT book_id, book_name FROM book WHERE book_name LIKE '%شعر%' LIMIT 15;")
for r in cursor.fetchall():
    print(r)

conn.close()

