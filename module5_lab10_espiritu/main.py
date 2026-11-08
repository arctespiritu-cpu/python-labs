"""Module 5 Lab 10 - Book Tracker with a Data Access Layer

main.py handles the menu, input validation, and output.
All SQL lives in database.py.
"""
import database as db

VALID_STATUS = ("unread", "reading", "read")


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


# ---------- Display helper ----------
def print_books(rows):
    """Print a list of book rows as a formatted table."""
    print(f"{'ID':<4} {'Title':<25} {'Author':<20} {'Genre':<12} {'Year':<6} Status")
    print("-" * 80)
    for r in rows:
        print(f"{r[0]:<4} {r[1]:<25} {r[2]:<20} {r[3]:<12} {r[4]:<6} {r[5]}")


# ---------- Menu actions ----------
def add_book():
    print("\n--- Add a New Book ---")
    title = get_text("Title: ")
    author = get_text("Author: ")
    genre = get_text("Genre: ")
    year = get_year("Year published: ")
    status = get_status("Read status (unread/reading/read): ")
    db.add_record(title, author, genre, year, status)
    print(f"Success: '{title}' was added.")


def view_books():
    print("\n--- Book List ---")
    rows = db.get_all_records()
    if not rows:
        print("No books found. Add one first!")
        return
    print_books(rows)


def filter_books():
    print("\n--- Filter Books by Status ---")
    status = get_status("Show which status? (unread/reading/read): ")
    rows = db.get_records_by_status(status)
    if not rows:
        print(f"No books with status '{status}'.")
        return
    print_books(rows)


def update_book():
    print("\n--- Update a Book ---")
    book_id = get_id("Enter the ID of the book to update: ")
    if not db.get_record_by_id(book_id):
        print(f"No book found with ID {book_id}.")
        return
    title = get_text("New title: ")
    status = get_status("New read status (unread/reading/read): ")
    db.update_record(book_id, title, status)
    print(f"Success: book {book_id} was updated.")


def delete_book():
    print("\n--- Delete a Book ---")
    book_id = get_id("Enter the ID of the book to delete: ")
    if not db.get_record_by_id(book_id):
        print(f"No book found with ID {book_id}.")
        return
    db.delete_record(book_id)
    print(f"Success: book {book_id} was deleted.")


def show_summary():
    """Summary report built from the stored records."""
    print("\n--- Summary Report ---")
    total = len(db.get_all_records())
    if total == 0:
        print("No books to summarize yet.")
        return
    print(f"Total books: {total}")
    print("\nBy read status:")
    for status, count in db.count_by_status():
        print(f"  {status:<10} {count}")
    print("\nBy genre:")
    for genre, count in db.count_by_genre():
        print(f"  {genre:<12} {count}")


# ---------- Main program flow ----------
def main():
    db.create_table()
    while True:
        print("\n=== Book Tracker ===")
        print("1 = Add book")
        print("2 = View all books")
        print("3 = Filter by status")
        print("4 = Update book")
        print("5 = Delete book")
        print("6 = Summary report")
        print("7 = Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            filter_books()
        elif choice == "4":
            update_book()
        elif choice == "5":
            delete_book()
        elif choice == "6":
            show_summary()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-7.")


if __name__ == "__main__":
    main()
