import sqlite3
from werkzeug.security import generate_password_hash

DB_PATH = 'users.db'

conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

# Update username from 'amit' to 'admin' and set password to 'admin123'
c.execute('UPDATE users SET username = ?, password = ? WHERE username = ?',
          ('admin', generate_password_hash('admin123'), 'amit'))

conn.commit()
conn.close()

print("User 'amit' updated to username 'admin' with password 'admin123'.")