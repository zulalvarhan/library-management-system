from db import get_connection
from datetime import datetime

# =========================
# CREATE LOAN
# =========================
def borrow_book(book_id, member_id):

    conn = get_connection()
    cur = conn.cursor()

        # Check if the book exists
    cur.execute("SELECT * FROM books WHERE book_id = ?", (book_id,))
    if cur.fetchone() is None:
        conn.close()
        print("Book not found.")
        return
    # Check if the book is already borrowed
    cur.execute(
        "SELECT status FROM books WHERE book_id = ?",
        (book_id,)
    )

    status = cur.fetchone()[0]

    if status == "BORROWED":
        conn.close()
        print("Book is already borrowed.")
        return
    
    # Check if the member exists
    cur.execute("SELECT * FROM members WHERE member_id = ?", (member_id,))
    if cur.fetchone() is None:
        conn.close()
        print("Member not found.")
        return

    loan_date = datetime.now().strftime("%Y-%m-%d")

    cur.execute(
        """
        INSERT INTO loans
        (book_id, member_id, loan_date)
        VALUES (?, ?, ?)
        """,
        (
            book_id,
            member_id,
            loan_date
        )
    )

    cur.execute(
        """
        UPDATE books
        SET status = 'BORROWED'
        WHERE book_id = ?
        """,
        (book_id,)
    )

    conn.commit()
    conn.close()


# =========================
# LIST LOANS
# =========================
def list_loans():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT
            loans.loan_id,
            books.title,
            members.name,
            loans.loan_date,
            books.status
        FROM loans
        JOIN books
            ON loans.book_id = books.book_id
        JOIN members
            ON loans.member_id = members.member_id
        """
    )

    loans = cur.fetchall()

    conn.close()

    return loans


# =========================
# RETURN BOOK
# =========================
def return_book(loan_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT book_id FROM loans WHERE loan_id = ?",
        (loan_id,)
    )

    result = cur.fetchone()

    if result:

        book_id = result[0]

        cur.execute(
            """
            UPDATE loans
            SET return_date = ?
            WHERE loan_id = ?
            """,
            (
                datetime.now().strftime("%Y-%m-%d"),
                loan_id
            )
        )

        cur.execute(
            """
            UPDATE books
            SET status = 'AVAILABLE'
            WHERE book_id = ?
            """,
            (book_id,)
        )

    conn.commit()
    conn.close()


# =========================
# DELETE LOAN
# =========================
def delete_loan(loan_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM loans WHERE loan_id = ?",
        (loan_id,)
    )

    conn.commit()
    conn.close()