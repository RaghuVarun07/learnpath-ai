import sqlite3
import bcrypt
import os

DB_PATH = "data/users.db"

def init_database():
    """Initialize SQLite database with required tables"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # User profiles table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            skills TEXT,
            target_role TEXT,
            experience_level TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    conn.commit()
    conn.close()
    print("✅ Database initialized!")

def register_user(username, email, password):
    """Register a new user"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # Hash password
        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        # Insert user
        cursor.execute("""
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
        """, (username, email, password_hash))

        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return {"success": True, "user_id": user_id, "message": "Registration successful!"}

    except sqlite3.IntegrityError:
        return {"success": False, "message": "Username or email already exists!"}

def login_user(username, password):
    """Login existing user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, username, email, password_hash
        FROM users WHERE username = ?
    """, (username,))

    user = cursor.fetchone()
    conn.close()

    if not user:
        return {"success": False, "message": "User not found!"}

    # Verify password
    if bcrypt.checkpw(password.encode("utf-8"), user[3].encode("utf-8")):
        return {
            "success": True,
            "user_id": user[0],
            "username": user[1],
            "email": user[2]
        }
    else:
        return {"success": False, "message": "Incorrect password!"}

def get_user(user_id):
    """Get user by ID"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, email FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    if user:
        return {"user_id": user[0], "username": user[1], "email": user[2]}
    return None
def update_password(email, new_password):
    """Update password for a user by email"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Check if email exists
    cursor.execute("SELECT id, username FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()

    if not user:
        conn.close()
        return {"success": False, "message": "No account found with this email!"}

    # Hash new password
    new_password_hash = bcrypt.hashpw(
        new_password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    # Update password
    cursor.execute("""
        UPDATE users SET password_hash = ?
        WHERE email = ?
    """, (new_password_hash, email))

    conn.commit()
    conn.close()
    return {"success": True, "message": f"Password updated successfully for {user[1]}!"}

def get_user_by_email(email):
    """Check if email exists"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, username FROM users WHERE email = ?", (email,))
    user = cursor.fetchone()
    conn.close()
    if user:
        return {"user_id": user[0], "username": user[1]}
    return None

if __name__ == "__main__":
    init_database()
    # Test registration
    result = register_user("varun", "varun@email.com", "password123")
    print(f"Register: {result}")
    # Test login
    result = login_user("varun", "password123")
    print(f"Login: {result}")