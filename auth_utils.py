import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

DB_PATH = 'users.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    # users table now includes is_admin flag
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        is_admin INTEGER DEFAULT 0
    )''')

    # If the users table existed without is_admin column, add it.
    c.execute("PRAGMA table_info(users)")
    cols = [row[1] for row in c.fetchall()]
    if 'is_admin' not in cols:
        c.execute('ALTER TABLE users ADD COLUMN is_admin INTEGER DEFAULT 0')

    c.execute('''CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        prediction TEXT,
        symptoms TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )''')
    conn.commit()
    conn.close()

def register_user(username, password, is_admin=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    # If no admin exists yet, make this user admin by default.
    if is_admin is None:
        c.execute('SELECT COUNT(*) FROM users WHERE is_admin = 1')
        is_admin = 1 if c.fetchone()[0] == 0 else 0

    try:
        c.execute('INSERT INTO users (username, password, is_admin) VALUES (?, ?, ?)',
                  (username, generate_password_hash(password), is_admin))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def verify_user(username, password):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT password FROM users WHERE username = ?', (username,))
    row = c.fetchone()
    conn.close()
    if row and check_password_hash(row[0], password):
        return True
    return False

def get_user_id(username):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT id FROM users WHERE username = ?', (username,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else None

def save_history(user_id, prediction, symptoms):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('INSERT INTO history (user_id, prediction, symptoms) VALUES (?, ?, ?)',
              (user_id, prediction, symptoms))
    conn.commit()
    conn.close()

def get_history(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT prediction, symptoms, timestamp FROM history WHERE user_id = ? ORDER BY timestamp DESC', (user_id,))
    rows = c.fetchall()
    conn.close()
    return rows


def is_admin(username):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT is_admin FROM users WHERE username = ?', (username,))
    row = c.fetchone()

    # If any admin exists, use that.
    c.execute('SELECT COUNT(*) FROM users WHERE is_admin = 1')
    admin_count = c.fetchone()[0]
    if admin_count == 0:
        # No admins yet: treat any logged-in user as admin until one is created.
        conn.close()
        return bool(row)

    if row and row[0]:
        conn.close()
        return True

    conn.close()
    return False


def get_all_users():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT id, username, is_admin FROM users ORDER BY username')
    users = c.fetchall()
    conn.close()
    return users


def delete_user(user_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('DELETE FROM history WHERE user_id = ?', (user_id,))
    c.execute('DELETE FROM users WHERE id = ?', (user_id,))
    conn.commit()
    conn.close()


def set_admin_status(user_id, is_admin=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    if is_admin is None:
        c.execute('SELECT is_admin FROM users WHERE id = ?', (user_id,))
        row = c.fetchone()
        if not row:
            conn.close()
            return False
        is_admin = 0 if row[0] else 1
    c.execute('UPDATE users SET is_admin = ? WHERE id = ?', (is_admin, user_id))
    conn.commit()
    conn.close()
    return True


def get_all_history():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        SELECT u.username, h.prediction, h.symptoms, h.timestamp
        FROM history h
        JOIN users u ON u.id = h.user_id
        ORDER BY h.timestamp DESC
    ''')
    rows = c.fetchall()
    conn.close()
    return rows
