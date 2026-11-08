"""Data access layer for the Book Tracker.

All SQLite code lives in this file. main.py only calls these functions.
"""
import sqlite3

DB_NAME = "books.db"


def connect_db():
    """Connect to the database (the file is created if it does not exist)."""
    try:
        return sqlite3.connect(DB_NAME)
    except sqlite3.Error as e:
        print(f"Could not connect to the database: {e}")
        raise SystemExit(1)


def create_table():
    """Create the books table if it does not already exist."""
    conn = connect_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id        INTEGER PRIMARY KEY AUTOINCREMENT,
            title          TEXT NOT NULL,
            author         TEXT NOT NULL,
            genre          TEXT NOT NULL,
            year_published INTEGER NOT NULL,
            read_status    TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


# ---------- CREATE ----------
def add_record(title, author, genre, year, status):
    """Insert a new book (parameterized query)."""
    conn = connect_db()
    conn.execute(
        "INSERT INTO books (title, author, genre, year_published, read_status) "
        "VALUES (?, ?, ?, ?, ?)",
        (title, author, genre, year, status),
    )
    conn.commit()
    conn.close()


# ---------- READ ----------
def get_all_records():
    """Return every book, ordered by ID."""
    conn = connect_db()
    rows = conn.execute("SELECT * FROM books ORDER BY book_id").fetchall()
    conn.close()
    return rows


def get_record_by_id(book_id):
    """Return one book, or None if the ID does not exist."""
    conn = connect_db()
    row = conn.execute(
        "SELECT * FROM books WHERE book_id = ?", (book_id,)
    ).fetchone()
    conn.close()
    return row


def get_records_by_status(status):
    """Return all books with a given read status."""
    conn = connect_db()
    rows = conn.execute(
        "SELECT * FROM books WHERE read_status = ? ORDER BY book_id", (status,)
    ).fetchall()
    conn.close()
    return rows


# ---------- UPDATE ----------
def update_record(book_id, title, status):
    """Update a book's title and read status."""
    conn = connect_db()
    conn.execute(
        "UPDATE books SET title = ?, read_status = ? WHERE book_id = ?",
        (title, status, book_id),
    )
    conn.commit()
    conn.close()


# ---------- DELETE ----------
def delete_record(book_id):
    """Delete a book by ID."""
    conn = connect_db()
    conn.execute("DELETE FROM books WHERE book_id = ?", (book_id,))
    conn.commit()
    conn.close()


# ---------- DATA PROCESSING ----------
def count_by_status():
    """Return (status, count) pairs, e.g. [('read', 3), ('unread', 2)]."""
    conn = connect_db()
    rows = conn.execute(
        "SELECT read_status, COUNT(*) FROM books GROUP BY read_status"
    ).fetchall()
    conn.close()
    return rows


def count_by_genre():
    """Return (genre, count) pairs, most common genre first."""
    conn = connect_db()
    rows = conn.execute(
        "SELECT genre, COUNT(*) FROM books GROUP BY genre ORDER BY COUNT(*) DESC"
    ).fetchall()
    conn.close()
    return rows
