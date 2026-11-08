"""Module 5 Lab 9 - Book Tracker (SQLite CRUD application)

A command-line app that stores books in a SQLite database and lets the
user Create, Read, Update, and Delete records.
"""
import sqlite3

DB_NAME = "books.db"
VALID_STATUS = ("unread", "reading", "read")


# ---------- Database connection and setup ----------
def connect_db():
    """Connect to the database (the file is created if it does not exist)."""
    try:
        return sqlite3.connect(DB_NAME)
    except sqlite3.Error as e:
        print(f"Could not connect to the database: {e}")
        raise SystemExit(1)


def create_table(conn):
    """Create the books table if it does not already exist."""
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id        INTEGER PRIMARY KEY AUTOINCREMENT,
            title          TEXT NOT NULL,
            author         TEXT NOT NULL,
            genre          TEXT,
            year_published INTEGER,
            read_status    TEXT NOT NULL
        )
    """)
    conn.commit()


# ---------- Input helpers (validation) ----------
def get_text(prompt):
    """Required text: cannot be blank."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be blank.")


def get_year(prompt):
    """Year must be a number between 1000 and 2100."""
    while True:
        value = input(prompt).strip()
        if value.isdigit() and 1000 <= int(value) <= 2100:
            return int(value)
        print("Please enter a valid 4-digit year.")


def get_status(prompt):
    """Status must be unread, reading, or read."""
    while True:
        value = input(prompt).strip().lower()
        if value in VALID_STATUS:
            return value
        print("Status must be: unread, reading, or read.")


def get_id(prompt):
    """Book ID must be a number."""
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            return int(value)
        print("Please enter a valid number.")


def book_exists(conn, book_id):
    """Return the book's row if it exists, otherwise None."""
    return conn.execute(
        "SELECT * FROM books WHERE book_id = ?", (book_id,)
    ).fetchone()


# ---------- CREATE ----------
def add_book(conn):
    print("\n--- Add a New Book ---")
    title = get_text("Title: ")
    author = get_text("Author: ")
    genre = get_text("Genre: ")
    year = get_year("Year published: ")
    status = get_status("Read status (unread/reading/read): ")

    # Parameterized query (safe from SQL injection)
    conn.execute(
        "INSERT INTO books (title, author, genre, year_published, read_status) "
        "VALUES (?, ?, ?, ?, ?)",
        (title, author, genre, year, status),
    )
    conn.commit()
    print(f"Success: '{title}' was added.")


# ---------- READ ----------
def view_books(conn):
    print("\n--- Book List ---")
    rows = conn.execute("SELECT * FROM books ORDER BY book_id").fetchall()
    if not rows:
        print("No books found. Add one first!")
        return
    print(f"{'ID':<4} {'Title':<25} {'Author':<20} {'Genre':<12} {'Year':<6} Status")
    print("-" * 80)
    for r in rows:
        print(f"{r[0]:<4} {r[1]:<25} {r[2]:<20} {r[3]:<12} {r[4]:<6} {r[5]}")


# ---------- UPDATE ----------
def update_book(conn):
    print("\n--- Update a Book ---")
    book_id = get_id("Enter the ID of the book to update: ")
    if not book_exists(conn, book_id):
        print(f"No book found with ID {book_id}.")
        return
    new_title = get_text("New title: ")
    new_status = get_status("New read status (unread/reading/read): ")

    conn.execute(
        "UPDATE books SET title = ?, read_status = ? WHERE book_id = ?",
        (new_title, new_status, book_id),
    )
    conn.commit()
    print(f"Success: book {book_id} was updated.")


# ---------- DELETE ----------
def delete_book(conn):
    print("\n--- Delete a Book ---")
    book_id = get_id("Enter the ID of the book to delete: ")
    if not book_exists(conn, book_id):
        print(f"No book found with ID {book_id}.")
        return
    conn.execute("DELETE FROM books WHERE book_id = ?", (book_id,))
    conn.commit()
    print(f"Success: book {book_id} was deleted.")


# ---------- Menu ----------
def main():
    conn = connect_db()
    create_table(conn)
    while True:
        print("\n=== Book Tracker ===")
        print("1 = Add record")
        print("2 = View records")
        print("3 = Update record")
        print("4 = Delete record")
        print("5 = Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_book(conn)
        elif choice == "2":
            view_books(conn)
        elif choice == "3":
            update_book(conn)
        elif choice == "4":
            delete_book(conn)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-5.")
    conn.close()


if __name__ == "__main__":
    main()
