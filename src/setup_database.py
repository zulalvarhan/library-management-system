import sqlite3
import os

# Database path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE_PATH = os.path.join(BASE_DIR, "library.db")

conn = sqlite3.connect(DATABASE_PATH)
cursor = conn.cursor()

# =========================
# BOOKS TABLE
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    status TEXT DEFAULT 'AVAILABLE'
)
""")

# =========================
# MEMBERS TABLE
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS members(
    member_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")

# =========================
# LOANS TABLE
# =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS loans(
    loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER NOT NULL,
    member_id INTEGER NOT NULL,
    loan_date TEXT NOT NULL,
    return_date TEXT,

    FOREIGN KEY(book_id) REFERENCES books(book_id),
    FOREIGN KEY(member_id) REFERENCES members(member_id)
)
""")

conn.commit()
conn.close()

print("Database created successfully!")