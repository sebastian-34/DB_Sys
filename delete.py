import sqlite3

conn = sqlite3.connect("points.db")

cursor = conn.cursor()

query = """
DELETE FROM points
;
"""

cursor.execute(query)
conn.commit()
conn.close()