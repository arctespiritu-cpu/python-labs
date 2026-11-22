"""Module 6 Assignment 1 - Secure Password Storage

Demonstrates safe password handling:
- passwords are NEVER stored in plaintext
- each password gets a random salt
- the salt + password are hashed with PBKDF2-HMAC-SHA256
- login re-hashes the entered password and compares it to the stored hash
"""
import getpass
import hashlib
import hmac
import json
import os

USERS_FILE = "users.json"
ITERATIONS = 100_000
MAX_ATTEMPTS = 3


# ---------- File helpers ----------
def load_users():
    """Load saved users from the JSON file (empty dict if no file yet)."""
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        return json.load(f)


def save_users(users):
    """Save users to the JSON file."""
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)


# ---------- Hashing ----------
def hash_password(password, salt):
    """Hash a password with a salt using PBKDF2-HMAC-SHA256."""
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, ITERATIONS
    ).hex()


# ---------- Validation ----------
def get_username(users):
    """Username cannot be blank and must be unique."""
    while True:
        username = input("Choose a username: ").strip()
        if not username:
            print("Username cannot be blank.")
        elif username in users:
            print("That username is already taken.")
        else:
            return username


def get_new_password():
    """Password must be at least 8 characters and entered twice."""
    while True:
        password = getpass.getpass("Choose a password (min 8 chars): ")
        if len(password) < 8:
            print("Password must be at least 8 characters.")
            continue
        if password != getpass.getpass("Confirm password: "):
            print("Passwords do not match.")
            continue
        return password


# ---------- Menu actions ----------
def register():
    print("\n--- Register ---")
    users = load_users()
    username = get_username(users)
    password = get_new_password()

    salt = os.urandom(16)  # random salt, unique per user
    users[username] = {
        "salt": salt.hex(),
        "password_hash": hash_password(password, salt),
    }
    save_users(users)
    print(f"Success: user '{username}' registered. Password stored as a hash.")


def login():
    print("\n--- Login ---")
    users = load_users()
    username = input("Username: ").strip()

    for attempt in range(1, MAX_ATTEMPTS + 1):
        password = getpass.getpass("Password: ")
        user = users.get(username)
        if user:
            salt = bytes.fromhex(user["salt"])
            attempt_hash = hash_password(password, salt)
            # compare_digest avoids timing attacks
            if hmac.compare_digest(attempt_hash, user["password_hash"]):
                print(f"Login successful. Welcome, {username}!")
                return
        remaining = MAX_ATTEMPTS - attempt
        if remaining:
            print(f"Invalid username or password. {remaining} attempt(s) left.")
    print("Too many failed attempts. Returning to menu.")


def view_stored_data():
    """Show what is actually stored, to prove no plaintext passwords exist."""
    print("\n--- Stored Data (users.json) ---")
    users = load_users()
    if not users:
        print("No users registered yet.")
        return
    for username, data in users.items():
        print(f"User: {username}")
        print(f"  Salt: {data['salt']}")
        print(f"  Hash: {data['password_hash']}")


# ---------- Main program flow ----------
def main():
    while True:
        print("\n=== Secure Login Demo ===")
        print("1 = Register")
        print("2 = Login")
        print("3 = View stored data")
        print("4 = Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            view_stored_data()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()
