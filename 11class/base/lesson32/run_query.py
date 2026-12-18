from pathlib import Path
import sqlite3

folder = Path(__file__).resolve().parent
sql = (folder / "query.sql").read_text(encoding="utf-8-sig")
db = (folder / "exhibition.sqlite").as_uri() + "?mode=ro"
try:
    with sqlite3.connect(db, uri=True) as conn:
        cursor = conn.execute(sql)
        print(" | ".join(column[0] for column in cursor.description))
        for row in cursor:
            print(" | ".join(map(str, row)))
except sqlite3.Error as error:
    print("Ошибка в запросе:", error)
