
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

DATABASE = "students.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def register_user(name, email, password):
    connection = get_connection()

    password_hash = generate_password_hash(password)

    try:
        connection.execute(
            "INSERT INTO students (name, email, password_hash) VALUES (?, ?, ?)",
            (name, email, password_hash)
        )

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


def login_user(email, password):
    connection = get_connection()

    student = connection.execute(
        "SELECT * FROM students WHERE email = ?",
        (email,)
    ).fetchone()

    connection.close()

    if student and check_password_hash(
        student["password_hash"], password
    ):
        return student

    return None
