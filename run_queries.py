import sqlite3

conn = sqlite3.connect("bluestock_mf.db")

with open("queries.sql", "r", encoding="utf-8") as file:
    sql = file.read()

queries = [q.strip() for q in sql.split(";") if q.strip()]

for i, query in enumerate(queries, 1):
    print("\n" + "=" * 60)
    print("QUERY", i)
    print("=" * 60)

    try:
        cursor = conn.execute(query)
        rows = cursor.fetchall()

        print("Columns:", [col[0] for col in cursor.description])
        print("Rows returned:", len(rows))

        for row in rows[:5]:
            print(row)

    except Exception as e:
        print("ERROR:", e)

conn.close()
