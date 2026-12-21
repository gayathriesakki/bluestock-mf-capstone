import sqlite3
import os

db_path = "bluestock_mf.db"

conn = sqlite3.connect(db_path)

with open("schema.sql", "r", encoding="utf-8") as file:
    schema = file.read()

conn.executescript(schema)
conn.commit()

tables = conn.execute("""
SELECT name
FROM sqlite_master
WHERE type = 'table'
ORDER BY name
""").fetchall()

print("DATABASE CREATED SUCCESSFULLY!")
print("\nDATABASE TABLES:")

for table in tables:
    print("-", table[0])

print("\nTOTAL TABLES:", len(tables))

conn.close()
