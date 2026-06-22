from db import get_connection

# =========================
# CREATE BOOK
# =========================
def add_book(title, author):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO books (title, author) VALUES (?, ?)",
        (title, author)
    )

    conn.commit()
    conn.close()


# =========================
# LIST BOOKS
# =========================
def list_books():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM books")

    books = cur.fetchall()

    conn.close()

    return books


# =========================
# UPDATE BOOK
# =========================
def update_book(book_id, new_title, new_author):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE books
        SET title = ?, author = ?
        WHERE book_id = ?
        """,
        (new_title, new_author, book_id)
    )

    conn.commit()
    conn.close()


# =========================
# DELETE BOOK
# =========================
def delete_book(book_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM books WHERE book_id = ?",
        (book_id,)
    )

    conn.commit()
    conn.close()