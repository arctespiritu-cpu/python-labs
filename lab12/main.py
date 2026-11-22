"""Module 6 Lab 12 - Secure Admin Console (demo)

An admin login demo that loads its sensitive settings from outside the
code (config.py reads config.env or environment variables).
main.py contains NO secrets.
"""
import getpass
import hashlib
import hmac

from config import ConfigError, load_config, mask_secret

ITERATIONS = 100_000
MAX_ATTEMPTS = 3


# ---------- Security helpers ----------
def hash_password(password, salt_hex):
    """Hash a password with the stored salt (PBKDF2-HMAC-SHA256)."""
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), ITERATIONS
    ).hex()


def login(config):
    """Ask for admin credentials. Returns True if login succeeds."""
    print("\n--- Admin Login ---")
    for attempt in range(1, MAX_ATTEMPTS + 1):
        username = input("Username: ").strip()
        password = getpass.getpass("Password: ")

        user_ok = hmac.compare_digest(username, config["ADMIN_USERNAME"])
        pass_ok = hmac.compare_digest(
            hash_password(password, config["ADMIN_SALT"]), config["ADMIN_HASH"]
        )
        if user_ok and pass_ok:
            print(f"Login successful. Welcome, {username}!")
            return True

        remaining = MAX_ATTEMPTS - attempt
        if remaining:
            print(f"Invalid username or password. {remaining} attempt(s) left.")
    print("Too many failed attempts. Access denied.")
    return False


# ---------- Admin menu actions ----------
def view_settings(config):
    """Show settings with secrets masked (never print full secrets)."""
    print("\n--- Current Settings (secrets masked) ---")
    print(f"Admin username: {config['ADMIN_USERNAME']}")
    print(f"Password hash:  {mask_secret(config['ADMIN_HASH'])}")
    print(f"API key:        {mask_secret(config['API_KEY'])}")


def simulated_api_lookup(config):
    """Simulate an API call that uses the protected API key."""
    print("\n--- Weather Lookup (simulated API) ---")
    city = input("Enter a city name: ").strip()
    # Validation: letters and spaces only, not blank
    if not city or not city.replace(" ", "").isalpha():
        print("Invalid city. Use letters only.")
        return
    print(f"Sending request for '{city}' with API key {mask_secret(config['API_KEY'])}")
    print(f"Result: {city.title()} - 36C, Sunny (simulated response)")


def admin_menu(config):
    while True:
        print("\n=== Admin Console ===")
        print("1 = View settings (masked)")
        print("2 = Simulated API lookup")
        print("3 = Logout")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            view_settings(config)
        elif choice == "2":
            simulated_api_lookup(config)
        elif choice == "3":
            print("Logged out. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-3.")


# ---------- Main program flow ----------
def main():
    try:
        config = load_config()
        print("Configuration loaded successfully.")
    except ConfigError as e:
        print(f"Configuration error: {e}")
        return  # stop safely, no crash and no secrets shown

    if login(config):
        admin_menu(config)


if __name__ == "__main__":
    main()
