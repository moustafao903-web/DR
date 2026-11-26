import sqlite3
from pathlib import Path

for db in (
    Path(r"F:\shamela_1\database\book\754\754.db"),
    Path(r"F:\shamela\database\book\754\26754.db"),
):
    print("\nDB", db, db.exists())
    if not db.exists():
        continue
    con = sqlite3.connect(db)
    print(con.execute("select name from sqlite_master where type='table'").fetchall())
    for name, in con.execute("select name from sqlite_master where type='table'"):
        print(name, [r[1] for r in con.execute(f'pragma table_info("{name}")')])
        print(con.execute(f'select * from "{name}" limit 3').fetchall())
