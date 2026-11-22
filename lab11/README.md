# Secure Password Storage Demo

**Module 6 Assignment 1**
Author: Arct Jasper D. Espiritu

## Description
A command-line Python program that registers users and verifies logins without ever storing a plaintext password. Passwords are salted and hashed before being saved to `users.json`.

## How It Works
1. **Register:** the user picks a username and password. The program creates a random 16-byte salt, hashes the password with PBKDF2-HMAC-SHA256 (100,000 iterations), and saves only the salt and hash.
2. **Login:** the program hashes the entered password with the user's saved salt and compares it to the stored hash. The original password is never needed.
3. **View stored data:** shows what is actually saved, to prove no readable passwords exist.

## Security Practices Used
- No plaintext password storage
- Unique random salt per user (identical passwords produce different hashes)
- Slow, standard hashing with `hashlib.pbkdf2_hmac`
- `hmac.compare_digest` for safe hash comparison
- Hidden password entry with `getpass`
- Generic error message on failed login (does not reveal whether the username exists)
- Login limited to 3 attempts

## Input Validation
- Username cannot be blank or already taken
- Password must be at least 8 characters
- Password must be confirmed by typing it twice

## How to Run
1. Install Python 3 (no extra libraries needed).
2. Open a terminal in this folder.
3. Run: `python main.py`
4. `users.json` is created automatically after the first registration.

## Known Limitations
- Meant for learning, not a production authentication system
- No password reset or account lockout timer
- Users are stored in a JSON file instead of a database
