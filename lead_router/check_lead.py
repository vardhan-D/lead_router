import sqlite3

conn = sqlite3.connect("leads.db")

cursor = conn.execute("SELECT * FROM leads")

rows = cursor.fetchall()

print(f"Number of rows: {len(rows)}")

for row in rows:
    print(row)

conn.close()