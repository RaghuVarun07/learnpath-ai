import sqlite3
import json
from datetime import datetime

DB_PATH = "data/users.db"

def init_progress_tables():
    """Initialize progress tracking tables"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Progress tracking table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            course_title TEXT NOT NULL,
            status TEXT DEFAULT 'not_started',
            rating INTEGER DEFAULT 0,
            completed_at TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    # Feedback table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            course_title TEXT NOT NULL,
            rating INTEGER NOT NULL,
            comment TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    conn.commit()
    conn.close()

def save_user_profile(user_id, skills, target_role, experience_level):
    """Save or update user profile"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Check if profile exists
    cursor.execute("SELECT id FROM user_profiles WHERE user_id = ?", (user_id,))
    existing = cursor.fetchone()

    skills_str = json.dumps(skills)

    if existing:
        cursor.execute("""
            UPDATE user_profiles
            SET skills = ?, target_role = ?, experience_level = ?, updated_at = ?
            WHERE user_id = ?
        """, (skills_str, target_role, experience_level, datetime.now(), user_id))
    else:
        cursor.execute("""
            INSERT INTO user_profiles (user_id, skills, target_role, experience_level)
            VALUES (?, ?, ?, ?)
        """, (user_id, skills_str, target_role, experience_level))

    conn.commit()
    conn.close()

def get_user_profile(user_id):
    """Get user profile"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT skills, target_role, experience_level
        FROM user_profiles WHERE user_id = ?
    """, (user_id,))
    profile = cursor.fetchone()
    conn.close()

    if profile:
        return {
            "skills": json.loads(profile[0]) if profile[0] else [],
            "target_role": profile[1],
            "experience_level": profile[2]
        }
    return None

def update_progress(user_id, course_title, status, rating=0):
    """Update course progress"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id FROM progress
        WHERE user_id = ? AND course_title = ?
    """, (user_id, course_title))
    existing = cursor.fetchone()

    completed_at = datetime.now() if status == "completed" else None

    if existing:
        cursor.execute("""
            UPDATE progress
            SET status = ?, rating = ?, completed_at = ?
            WHERE user_id = ? AND course_title = ?
        """, (status, rating, completed_at, user_id, course_title))
    else:
        cursor.execute("""
            INSERT INTO progress (user_id, course_title, status, rating, completed_at)
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, course_title, status, rating, completed_at))

    conn.commit()
    conn.close()

def get_user_progress(user_id):
    """Get all progress for a user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT course_title, status, rating, completed_at
        FROM progress WHERE user_id = ?
    """, (user_id,))
    rows = cursor.fetchall()
    conn.close()

    return [{
        "course_title": r[0],
        "status": r[1],
        "rating": r[2],
        "completed_at": r[3]
    } for r in rows]

def save_feedback(user_id, course_title, rating, comment=""):
    """Save course feedback"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO feedback (user_id, course_title, rating, comment)
        VALUES (?, ?, ?, ?)
    """, (user_id, course_title, rating, comment))
    conn.commit()
    conn.close()
def init_streak_table():
    """Initialize streak tracking table"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS streaks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL UNIQUE,
            current_streak INTEGER DEFAULT 0,
            longest_streak INTEGER DEFAULT 0,
            last_login_date TEXT,
            total_days INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)
    conn.commit()
    conn.close()

def update_streak(user_id):
    """Update user login streak"""
    from datetime import date, timedelta
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    today = str(date.today())

    # Get existing streak
    cursor.execute("SELECT * FROM streaks WHERE user_id = ?", (user_id,))
    streak_data = cursor.fetchone()

    if not streak_data:
        # First time login
        cursor.execute("""
            INSERT INTO streaks (user_id, current_streak, longest_streak,
            last_login_date, total_days)
            VALUES (?, 1, 1, ?, 1)
        """, (user_id, today))
        conn.commit()
        conn.close()
        return {"current_streak": 1, "longest_streak": 1, "total_days": 1, "is_new": True}

    current_streak = streak_data[2]
    longest_streak = streak_data[3]
    last_login = streak_data[4]
    total_days = streak_data[5]

    yesterday = str(date.today() - timedelta(days=1))

    if last_login == today:
        # Already logged in today
        conn.close()
        return {
            "current_streak": current_streak,
            "longest_streak": longest_streak,
            "total_days": total_days,
            "is_new": False
        }
    elif last_login == yesterday:
        # Consecutive day — increase streak
        current_streak += 1
        longest_streak = max(longest_streak, current_streak)
        total_days += 1
    else:
        # Streak broken
        current_streak = 1
        total_days += 1

    cursor.execute("""
        UPDATE streaks SET current_streak=?, longest_streak=?,
        last_login_date=?, total_days=?
        WHERE user_id=?
    """, (current_streak, longest_streak, today, total_days, user_id))

    conn.commit()
    conn.close()

    return {
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "total_days": total_days,
        "is_new": True
    }

def get_streak(user_id):
    """Get user streak data"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM streaks WHERE user_id = ?", (user_id,))
    data = cursor.fetchone()
    conn.close()

    if data:
        return {
            "current_streak": data[2],
            "longest_streak": data[3],
            "last_login_date": data[4],
            "total_days": data[5]
        }
    return {
        "current_streak": 0,
        "longest_streak": 0,
        "last_login_date": None,
        "total_days": 0
    }
if __name__ == "__main__":
    init_progress_tables()
    save_user_profile(1, ["python", "pandas", "sql"], "Data Analyst", "Beginner")
    profile = get_user_profile(1)
    print(f"Profile: {profile}")
    update_progress(1, "SQL for Data Science", "completed", 5)
    progress = get_user_progress(1)
    print(f"Progress: {progress}")