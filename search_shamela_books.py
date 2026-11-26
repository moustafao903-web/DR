import sqlite3
from pathlib import Path

for root in (Path(r"F:\shamela"), Path(r"F:\shamela_1")):
    con = sqlite3.connect(root / "database" / "master.db")
    print("\nROOT", root)
    terms = ("شتيو", "ديوان علي", "ديوان الإمام علي", "نهج البلاغة", "آداب نافعة", "موارد الظمآن", "المنتظم")
    for term in terms:
        rows = con.execute(
            """select b.book_id,b.book_name,b.book_date,b.authors,b.main_author,
                      b.major_ondisk,b.minor_ondisk,b.printed,b.meta_data
               from book b where b.book_name like ? order by b.book_id""",
            (f"%{term}%",),
        ).fetchall()
        if rows:
            print("TERM", term)
            for row in rows:
                print(row)

    print("ALL_DOWNLOADED")
    rows = con.execute(
        """select b.book_id,b.book_name,b.book_date,b.authors,b.main_author,
                  b.major_ondisk,b.minor_ondisk,b.printed
           from book b where b.major_ondisk=1 or b.minor_ondisk=1
           order by b.book_id"""
    ).fetchall()
    print("COUNT", len(rows))
    for row in rows:
        if any(x in row[1] for x in ("علي بن أبي طالب", "الإمام علي", "نهج البلاغة", "المنتظم", "آداب نافعة", "موارد الظمآن")):
            print(row)
