import sqlite3
from pathlib import Path

out = Path(r"F:\DR\catalog_hits.txt")
lines = []
for root in (Path(r"F:\shamela"), Path(r"F:\shamela_1")):
    con = sqlite3.connect(root / "database" / "master.db")
    lines.append(f"ROOT {root}")
    terms = ("نهج البلاغة", "ديوان", "شتيو", "أدب الدنيا والدين", "غرر الحكم", "رابعة")
    for term in terms:
        rows = con.execute(
            "select b.book_id,b.book_name,b.book_date,a.author_name,b.major_ondisk,b.minor_ondisk "
            "from book b left join author a on a.author_id=b.main_author "
            "where b.book_name like ? order by b.book_id",
            (f"%{term}%",),
        ).fetchall()
        lines.append(f"TERM {term}")
        for row in rows:
            lines.append(repr(row))
out.write_text("\n".join(lines), encoding="utf-8")
