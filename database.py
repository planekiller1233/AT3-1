import sqlite3
import hashlib
import os

os.chdir(r"C:\Users\aweso\OneDrive\Desktop\Software Major Project")

DB_PATH = "hsc_users.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS question_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            module TEXT NOT NULL,
            question TEXT NOT NULL,
            attempted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
    conn.commit()
    conn.close()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    init_db()
    try:
        conn = get_connection()
        c = conn.cursor()
        c.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)",
                  (username, hash_password(password)))
        conn.commit()
        conn.close()
        return True, "Account created successfully!"
    except sqlite3.IntegrityError:
        return False, "Username already exists."

def login_user(username, password):
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id, username FROM users WHERE username=? AND password_hash=?",
              (username, hash_password(password)))
    row = c.fetchone()
    conn.close()
    if row:
        return True, {"id": row[0], "username": row[1]}
    return False, "Invalid username or password."

def log_question(user_id, module, question):
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO question_attempts (user_id, module, question)
        VALUES (?, ?, ?)
    """, (user_id, module, question))
    conn.commit()
    conn.close()

def get_attempts(user_id):
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT module, question, attempted_at
        FROM question_attempts
        WHERE user_id = ?
        ORDER BY attempted_at DESC
    """, (user_id,))
    rows = c.fetchall()
    conn.close()
    return rows

def get_attempts_by_module(user_id):
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT module, COUNT(*) as count
        FROM question_attempts
        WHERE user_id = ?
        GROUP BY module
    """, (user_id,))
    rows = c.fetchall()
    conn.close()
    return {r[0]: r[1] for r in rows}

def get_total_attempts(user_id):
    init_db()
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM question_attempts WHERE user_id = ?",
              (user_id,))
    count = c.fetchone()[0]
    conn.close()
    return count

init_db()