from db import get_connection

# =========================
# CREATE MEMBER
# =========================
def add_member(name):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO members (name) VALUES (?)",
        (name,)
    )

    conn.commit()
    conn.close()


# =========================
# LIST MEMBERS
# =========================
def list_members():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM members")

    members = cur.fetchall()

    conn.close()

    return members


# =========================
# UPDATE MEMBER
# =========================
def update_member(member_id, new_name):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        UPDATE members
        SET name = ?
        WHERE member_id = ?
        """,
        (new_name, member_id)
    )

    conn.commit()
    conn.close()


# =========================
# DELETE MEMBER
# =========================
def delete_member(member_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM members WHERE member_id = ?",
        (member_id,)
    )

    conn.commit()
    conn.close()