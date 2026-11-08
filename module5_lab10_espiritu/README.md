# Book Tracker (with Data Access Layer)

**Module 5 Lab 10**
Author: Arct Jasper D. Espiritu

## Description
A command-line Python app that manages a book collection in SQLite. This is a refactored version of my Lab 9 Book Tracker: all database code now lives in `database.py`, and `main.py` only handles the menu, validation, and output.

## Files
- `main.py`: menu, input validation, and console output
- `database.py`: data access layer (all SQL)
- `books.db`: created automatically on first run

## Table: `books`
| Field | Type | Notes |
|---|---|---|
| book_id | INTEGER | Primary key (auto-increment) |
| title | TEXT | Required |
| author | TEXT | Required |
| genre | TEXT | Required |
| year_published | INTEGER | Valid 4-digit year |
| read_status | TEXT | unread, reading, or read |

## How to Run
1. Install Python 3 (no extra libraries needed).
2. Open a terminal in this folder.
3. Run: `python main.py`

## Features
- Add, view, update, and delete books (CRUD)
- Filter books by read status
- Summary report: total books, count by read status, and count by genre (calculated from the database records)

## Data Access Functions (`database.py`)
`connect_db()`, `create_table()`, `add_record()`, `get_all_records()`, `get_record_by_id()`, `get_records_by_status()`, `update_record()`, `delete_record()`, `count_by_status()`, `count_by_genre()`

## Input Validation
- Title, author, and genre cannot be blank
- Year must be a valid 4-digit number
- Read status must be unread, reading, or read
- Book ID must be numeric and must exist before update or delete

## Reflection
**What improvements did you make to your structure?**
I split the Lab 9 code into two files. All SQL moved into `database.py` as reusable functions, and `main.py` now only controls the program flow. I also added a status filter and a summary report.

**Why is separating database logic useful?**
It keeps the code organized and easier to fix. If the table or a query changes, I only edit `database.py` instead of searching through the whole program. The same functions can also be reused in other parts of the app.

**What was the most difficult part?**
Deciding what belongs in each file. Validation and printing stay in `main.py`, while anything that touches the database goes in `database.py`.

**What would you improve next?**
I would add a search by title, let the user update more fields, and ask for confirmation before deleting a record.
