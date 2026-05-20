import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# عرض جميع الطلاب
cursor.execute("SELECT * FROM students")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()