"""Basic user registration and login using the Python standard library."""
import hashlib
import hmac
import os
from storage import load_data, save_data

def _hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, 100_000
    ).hex()

def register(username, password):
    if not isinstance(username, str):
        raise ValueError("Username cannot be empty.")
    if not isinstance(password, str):
        raise ValueError("Password must contain at least 8 characters.")
    username = username.strip()
    if not username:
        raise ValueError("Username cannot be empty.")
    if len(password) < 8:
        raise ValueError("Password must contain at least 8 characters.")

    data = load_data()
    if username in data["users"]:
        raise ValueError("That username already exists.")

    salt = os.urandom(16)
    data["users"][username] = {
        "salt": salt.hex(),
        "password_hash": _hash_password(password, salt)
    }
    data["expenses"].setdefault(username, [])
    data["budgets"].setdefault(username, {})
    save_data(data)

def login(username, password):
    if not isinstance(username, str) or not isinstance(password, str):
        return False
    user = load_data()["users"].get(username)
    if not user:
        return False
    salt = bytes.fromhex(user["salt"])
    password_hash = _hash_password(password, salt)
    return hmac.compare_digest(password_hash, user["password_hash"])
