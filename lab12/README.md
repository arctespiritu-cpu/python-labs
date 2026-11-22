# Secure Admin Console (Demo)

**Module 6 Lab 12: Protect Sensitive Data and Secure Configuration Handling**
Author: Arct Jasper D. Espiritu

## Description
A command-line admin login demo. The admin logs in, views masked settings, and runs a simulated API lookup. All sensitive settings are loaded from outside the code, so `main.py` contains no secrets.

## Files
- `main.py`: application logic (login, menu, simulated API call)
- `config.py`: configuration loading, validation, and secret masking
- `config.env`: demo settings (placeholder values only)
- `config.env.example`: safe template showing which settings are needed
- `.gitignore`: keeps `config.env` out of version control

## How to Run
1. Install Python 3 (no extra libraries needed).
2. Open a terminal in this folder.
3. Run: `python main.py`
4. Demo login: username `admin`, password `SecurePass123` (demo only).

## Configuration
Settings are read from environment variables first, then from `config.env`:
| Setting | Purpose |
|---|---|
| ADMIN_USERNAME | Admin account name |
| ADMIN_SALT | Random salt for the password hash |
| ADMIN_HASH | Hash of the admin password (no plaintext password stored) |
| API_KEY | Demo API key used by the simulated lookup |

## Security Explanation
**What data is sensitive:** the admin password hash and salt, and the API key. The admin username is also treated as protected admin-only information.

**What I changed to improve security:**
- Moved all secrets out of `main.py` into `config.env` / environment variables
- Separated configuration code (`config.py`) from application logic (`main.py`)
- Store a salted PBKDF2 hash instead of a plaintext password
- Mask secrets when displaying settings and never print full secrets
- Validate settings and show a clear message if any are missing or invalid
- Added `.gitignore` so `config.env` is not committed

**Why hard-coding secrets is risky:** anyone who can see the source code or the Git history can read the secret. Once a secret is committed or shared, it can be copied and misused, and removing it later does not erase it from history.

**Remaining limitation:** `config.env` is a plain text file, so anyone with access to the machine can read it. A production system should use a secret manager or encrypted storage. Also, the demo password is listed in this README only so the project can be tested.

## Input Validation
- Missing, blank, or placeholder settings are rejected with a clear message
- `ADMIN_HASH` and `ADMIN_SALT` must be valid hex
- City names must be letters only
- Menu choices must be valid, and login is limited to 3 attempts

## Testing the Missing Configuration
Rename `config.env` to `config_old.env` (or delete a line from it) and run `python main.py`. The program prints a configuration error and stops safely. Rename it back afterward.

## Note on Committing Files
In a real project, `config.env` should **never** be committed (it is listed in `.gitignore`). It is included in this submission only because it contains demo values and the program needs it to run. Only `config.env.example` would normally be committed.
