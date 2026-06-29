import sqlite3


class Database:

    def __init__(self):
        self.conn = sqlite3.connect("student.db")
        self.cur = self.conn.cursor()

        self.cur.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            gender TEXT,
            course TEXT,
            semester TEXT,
            phone TEXT,
            email TEXT
        )
        """)

        self.conn.commit()

    def insert(self, name, age, gender, course, semester, phone, email):
        self.cur.execute("""
        INSERT INTO students
        (name, age, gender, course, semester, phone, email)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, age, gender, course, semester, phone, email))

        self.conn.commit()

    def fetch(self):
        self.cur.execute("SELECT * FROM students")
        return self.cur.fetchall()

    def update(self, id, name, age, gender, course, semester, phone, email):
        self.cur.execute("""
        UPDATE students
        SET
        name=?,
        age=?,
        gender=?,
        course=?,
        semester=?,
        phone=?,
        email=?
        WHERE id=?
        """, (
            name,
            age,
            gender,
            course,
            semester,
            phone,
            email,
            id
        ))

        self.conn.commit()

    def delete(self, id):
        self.cur.execute(
            "DELETE FROM students WHERE id=?",
            (id,)
        )
        self.conn.commit()

    def search(self, keyword):
        self.cur.execute("""
        SELECT * FROM students
        WHERE
        name LIKE ?
        OR
        course LIKE ?
        """, (
            f"%{keyword}%",
            f"%{keyword}%"
        ))

        return self.cur.fetchall()

    def close(self):
        self.conn.close()