import sqlite3
from pathlib import Path

out = Path(r"F:\DR\target_register.txt")
lines = []
for root in (Path(r"F:\shamela"), Path(r"F:\shamela_1")):
    db = root / "database" / "master.db"
    con = sqlite3.connect(db)
    lines.append(f"\nROOT={root}")
    terms = ("شتيو", "ديوان علي", "ديوان الإمام علي", "نهج البلاغة", "آداب نافعة", "موارد الظمآن", "المنتظم")
    for term in terms:
        rows = con.execute(
            "select book_id,book_name,book_date,authors,main_author,major_ondisk,minor_ondisk,printed,meta_data from book where book_name like ? order by book_id",
            (f"%{term}%",),
        ).fetchall()
        if rows:
            lines.append(f"TERM={term}")
            for row in rows:
                lines.append(repr(row))

    lines.append("CANDIDATE_AUTHOR_MATCHES")
    rows = con.execute(
        "select b.book_id,b.book_name,b.book_date,b.authors,b.main_author,b.major_ondisk,b.minor_ondisk,b.printed "
        "from book b join author a on a.author_id=b.main_author "
        "where a.author_name like ? or b.book_name like ? "
        "order by b.book_id",
        ("%علي%", "%الإمام علي%"),
    ).fetchall()
    for row in rows:
        lines.append(repr(row))

out.write_text("\n".join(lines), encoding="utf-8")
