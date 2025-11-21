# main.py
import sqlite3

DB_NAME = "result.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn

def setup_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        roll TEXT UNIQUE NOT NULL
    )
    """)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS marks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        roll TEXT NOT NULL,
        subject TEXT NOT NULL,
        marks INTEGER NOT NULL
    )
    """)
    conn.commit()
    conn.close()

def safe_input_int(prompt):
    while True:
        s = input(prompt).strip()
        if s.isdigit():
            return int(s)
        print("Please enter a valid number.")

def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    roll = input("Enter roll number: ").strip()
    if not roll:
        print("Roll cannot be empty.")
        return
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO students(name, roll) VALUES (?, ?)", (name, roll))
        conn.commit()
        print("✔ Student added successfully.")
    except sqlite3.IntegrityError:
        print("❌ Roll number already exists. Try a different roll.")
    finally:
        conn.close()

def add_marks():
    roll = input("Enter roll number: ").strip()
    if not roll:
        print("Roll cannot be empty.")
        return
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name FROM students WHERE roll = ?", (roll,))
    student = cur.fetchone()
    if not student:
        print("❌ Student not found. First add the student.")
        conn.close()
        return

    subject = input("Enter subject name: ").strip()
    if not subject:
        print("Subject cannot be empty.")
        conn.close()
        return
    marks = safe_input_int("Enter marks (0-100): ")
    if marks < 0 or marks > 100:
        print("Marks must be between 0 and 100.")
        conn.close()
        return

    cur.execute("INSERT INTO marks(roll, subject, marks) VALUES (?, ?, ?)",
                (roll, subject, marks))
    conn.commit()
    conn.close()
    print("✔ Marks added successfully.")

def view_result():
    roll = input("Enter roll number: ").strip()
    if not roll:
        print("Roll cannot be empty.")
        return
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name FROM students WHERE roll = ?", (roll,))
    student = cur.fetchone()
    if not student:
        print("❌ No such student.")
        conn.close()
        return

    cur.execute("SELECT subject, marks FROM marks WHERE roll = ?", (roll,))
    rows = cur.fetchall()
    conn.close()

    print("\n========= RESULT =========")
    print("Name :", student[0])
    print("Roll :", roll)
    if not rows:
        print("No marks entered yet.")
        print("==========================\n")
        return
    total = 0
    for subject, marks in rows:
        print(f"{subject} : {marks}")
        total += marks
    percentage = total / len(rows)
    print("--------------------------")
    print("Total Marks :", total)
    print("Percentage  :", round(percentage, 2))
    print("Status      :", "PASS" if percentage >= 33 else "FAIL")
    print("==========================\n")

def show_menu():
    print("\n===== Student Result Management =====")
    print("1. Add Student")
    print("2. Add Marks")
    print("3. View Result")
    print("4. Exit")

def main():
    setup_db()
    while True:
        show_menu()
        choice = input("Enter choice (1-4): ").strip()
        if choice == '1':
            add_student()
        elif choice == '2':
            add_marks()
        elif choice == '3':
            view_result()
        elif choice == '4':
            print("Exiting... Good luck!")
            break
        else:
            print("Invalid choice. Enter 1-4.")

if __name__ == "__main__":
    main()
