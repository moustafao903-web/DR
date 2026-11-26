import sqlite3
import os

master_path = r'F:\shamela\database\master.db'
conn_master = sqlite3.connect(master_path)
cursor_master = conn_master.cursor()

cursor_master.execute("SELECT book_id, book_name, authors FROM book WHERE book_name LIKE '%علي%' LIMIT 30;")
print("Books with علي:")
for r in cursor_master.fetchall():
    print(r)

conn_master.close()

