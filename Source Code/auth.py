# auth.py
# ROLE: Authentication Handler
# Simple in-memory user database with login and register functions

import hashlib
from typing import Tuple, Optional

# ================================================================================
# In-Memory User Database
# ================================================================================
# Structure: {"username": {"password_hash": "...", "email": "..."}}
users_database = {}

# ================================================================================
# Helper Functions
# ================================================================================

def hash_password(password: str) -> str:
    """Hash a password using SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()


def validate_username(username: str) -> Tuple[bool, str]:
    """Validate username format."""
    if len(username) < 3:
        return False, "Username must be at least 3 characters long."
    if len(username) > 20:
        return False, "Username must be at most 20 characters long."
    if not username.isalnum():
        return False, "Username can only contain letters and numbers."
    return True, ""


def validate_password(password: str) -> Tuple[bool, str]:
    """Validate password strength."""
    if len(password) < 6:
        return False, "Password must be at least 6 characters long."
    if len(password) > 50:
        return False, "Password must be at most 50 characters long."
    return True, ""


def validate_email(email: str) -> Tuple[bool, str]:
    """Basic email validation."""
    if "@" not in email or "." not in email:
        return False, "Please enter a valid email address."
    if len(email) > 100:
        return False, "Email is too long."
    return True, ""


# ================================================================================
# Authentication Functions
# ================================================================================

def register(username: str, password: str, email: str) -> Tuple[bool, str]:
    """
    Register a new user.
    
    Args:
        username (str): The desired username
        password (str): The desired password
        email (str): The user's email address
    
    Returns:
        Tuple[bool, str]: (Success status, Message)
    """
    # Validate inputs
    valid_username, username_msg = validate_username(username)
    if not valid_username:
        return False, username_msg
    
    valid_password, password_msg = validate_password(password)
    if not valid_password:
        return False, password_msg
    
    valid_email, email_msg = validate_email(email)
    if not valid_email:
        return False, email_msg
    
    # Check if username already exists
    if username in users_database:
        return False, "Username already exists. Please choose a different one."
    
    # Check if email already exists
    for user_data in users_database.values():
        if user_data["email"] == email:
            return False, "Email already registered. Please use a different email or log in."
    
    # Register the user
    users_database[username] = {
        "password_hash": hash_password(password),
        "email": email
    }
    
    return True, "Registration successful! Please log in with your credentials."


def login(username: str, password: str) -> Tuple[bool, str]:
    """
    Log in a user.
    
    Args:
        username (str): The username
        password (str): The password
    
    Returns:
        Tuple[bool, str]: (Success status, Message)
    """
    # Check if username exists
    if username not in users_database:
        return False, "Username not found. Please register first."
    
    # Verify password
    password_hash = hash_password(password)
    if users_database[username]["password_hash"] != password_hash:
        return False, "Incorrect password. Please try again."
    
    return True, f"Welcome back, {username}!"


def user_exists(username: str) -> bool:
    """Check if a user exists in the database."""
    return username in users_database


def get_user_email(username: str) -> Optional[str]:
    """Get a user's email address."""
    if username in users_database:
        return users_database[username]["email"]
    return None


def logout() -> str:
    """Log out a user."""
    return "Logged out successfully!"
