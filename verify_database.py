import sqlite3

conn = sqlite3.connect("bluestock_mf.db")
conn.execute("PRAGMA foreign_keys = ON")

print("DATABASE INTEGRITY:")
print(conn.execute("PRAGMA integrity_check").fetchall())

print("\nFOREIGN KEY CHECK:")
errors = conn.execute("PRAGMA foreign_key_check").fetchall()

if len(errors) == 0:
    print("No foreign key errors found!")
else:
    print(errors)

conn.close()
