import sqlite3
from pathlib import Path

roots = [Path(r"F:\shamela"), Path(r"F:\shamela_1")]
terms = ["شتيو", "ديوان الإمام علي", "ديوان علي", "الإمام علي", "نهج البلاغة", "آداب نافعة", "موارد الظمآن", "المنتظم"]

for root in roots:
    db = root / "database" / "master.db"
    print("\nROOT", root, "DB", db.exists())
    if not db.exists():
        continue
    con = sqlite3.connect(db)
    print("TABLES", con.execute("select name from sqlite_master where type='table'").fetchall())
    for table in con.execute("select name from sqlite_master where type='table'").fetchall():
        name = table[0]
        cols = [r[1] for r in con.execute(f'pragma table_info("{name}")')]
        print(name, cols)
    print("MATCHES")
    for table in con.execute("select name from sqlite_master where type='table'").fetchall():
        name = table[0]
        cols = [r[1] for r in con.execute(f'pragma table_info("{name}")')]
        text_cols = [c for c in cols if c.lower().startswith(("name","title","book","author")) or "name" in c.lower()]
        if not text_cols:
            continue
        for term in terms:
            where = " OR ".join(f'"{c}" LIKE ?' for c in text_cols)
            try:
                rows = con.execute(f'SELECT * FROM "{name}" WHERE {where} LIMIT 100', tuple([f"%{term}%"] * len(text_cols))).fetchall()
                for row in rows:
                    print(name, term, row)
            except Exception as e:
                pass
