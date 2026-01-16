import sqlite3

conn = sqlite3.connect("points.db")

cursor = conn.cursor()

query = """
Insert into points(x, y)
values 
(2, 5),
(9, 1),
(16, 7);
"""
#second time with (2, 7), #third time with whatever
cursor.execute(query)
conn.commit()
conn.close()

