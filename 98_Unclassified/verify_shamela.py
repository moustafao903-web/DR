import sqlite3
import os

master_path = r'F:\shamela\database\master.db'
if os.path.exists(master_path):
    conn = sqlite3.connect(master_path)
    cursor = conn.cursor()
    cursor.execute("SELECT book_id, book_name, authors FROM book WHERE book_name LIKE '%علي%' OR book_name LIKE '%ديوان%' OR book_name LIKE '%نهج%' LIMIT 50;")
    books = cursor.fetchall()
    print(f"Found books: {len(books)}")
    for b in books:
        print(b)
    conn.close()






