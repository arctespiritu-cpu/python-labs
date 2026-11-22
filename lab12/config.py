"""Configuration handling for the Secure Admin Console.

All loading and validation of settings lives here, so main.py never
contains secrets. Settings come from environment variables first, then
from the external file config.env.
"""
import os
import string

CONFIG_FILE = "config.env"
REQUIRED_KEYS = ["ADMIN_USERNAME", "ADMIN_SALT", "ADMIN_HASH", "API_KEY"]
PLACEHOLDER_API_KEY = "YOUR_API_KEY_HERE"


class ConfigError(Exception):
    """Raised when configuration is missing or invalid."""


def read_config_file(path):
    """Read KEY=VALUE lines from the config file (empty dict if no file)."""
    values = {}
    if not os.path.exists(path):
        return values
    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values


def is_hex(text):
    """True if the text only contains hexadecimal characters."""
    return all(c in string.hexdigits for c in text)


def load_config():
    """Load and validate settings. Raises ConfigError with a clear message."""
    file_values = read_config_file(CONFIG_FILE)
    config = {}
    missing = []

    for key in REQUIRED_KEYS:
        # Environment variable wins over the file
        value = os.environ.get(key) or file_values.get(key)
        if value:
            config[key] = value
        else:
            missing.append(key)

    if missing:
        raise ConfigError(
            f"Missing setting(s): {', '.join(missing)}. "
            f"Add them to {CONFIG_FILE} or set them as environment variables."
        )

    # Validate the values themselves
    if len(config["ADMIN_HASH"]) != 64 or not is_hex(config["ADMIN_HASH"]):
        raise ConfigError("ADMIN_HASH is invalid (expected 64 hex characters).")
    if not is_hex(config["ADMIN_SALT"]):
        raise ConfigError("ADMIN_SALT is invalid (expected hex characters).")
    if config["API_KEY"] == PLACEHOLDER_API_KEY:
        raise ConfigError("API_KEY is still the placeholder. Set a real value.")

    return config


def mask_secret(value):
    """Show only the first 4 characters of a secret, e.g. 'demo****'."""
    return value[:4] + "*" * 6
