# Book Tracker

**Module 5 Lab 9: SQLite CRUD Application**
Author: Arct Jasper D. Espiritu

## Description
A command-line Python app that stores a personal book collection in a SQLite database. Users can add, view, update, and delete books through a simple menu.

## Table: `books`
| Field | Type | Notes |
|---|---|---|
| book_id | INTEGER | Primary key (auto-increment) |
| title | TEXT | Required |
| author | TEXT | Required |
| genre | TEXT | |
| year_published | INTEGER | Must be a valid year |
| read_status | TEXT | unread, reading, or read |

## How to Run
1. Install Python 3 (no extra libraries needed).
2. Open a terminal in this folder.
3. Run: `python main.py`
4. The database file `books.db` is created automatically on first run.

## CRUD Features
- **Create:** add a book with validated input (parameterized INSERT)
- **Read:** view all books in a formatted table, with a friendly message if empty
- **Update:** change a book's title and read status by ID (checks the ID exists)
- **Delete:** remove a book by ID (checks the ID exists)

## Input Validation
- Title, author, and genre cannot be blank
- Year must be a 4-digit number
- Read status must be unread, reading, or read
- Book ID must be numeric

## Known Limitations
- Command-line only (no GUI)
- Update only changes title and read status
- No search or sort options
- No confirmation prompt before deleting
