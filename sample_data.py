# sample_data.py - run once to populate example data
import sqlite3
DB_NAME = "result.db"

conn = sqlite3.connect(DB_NAME)
cur = conn.cursor()

# ensure tables exist
cur.execute("""CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, roll TEXT UNIQUE NOT NULL)""")
cur.execute("""CREATE TABLE IF NOT EXISTS marks(id INTEGER PRIMARY KEY AUTOINCREMENT, roll TEXT NOT NULL, subject TEXT NOT NULL, marks INTEGER NOT NULL)""")

# insert sample student and marks
try:
    cur.execute("INSERT INTO students(name, roll) VALUES (?, ?)", ("Rahul", "101"))
except sqlite3.IntegrityError:
    pass

# sample marks
cur.execute("DELETE FROM marks WHERE roll = ?", ("101",))
cur.execute("INSERT INTO marks(roll, subject, marks) VALUES (?, ?, ?)", ("101", "Maths", 78))
cur.execute("INSERT INTO marks(roll, subject, marks) VALUES (?, ?, ?)", ("101", "Science", 67))
cur.execute("INSERT INTO marks(roll, subject, marks) VALUES (?, ?, ?)", ("101", "English", 72))

conn.commit()
conn.close()
print("Sample data inserted.")
