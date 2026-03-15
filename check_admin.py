import sqlite3
import os

conn = sqlite3.connect('users.db')
c = conn.cursor()

c.execute('SELECT id, username, is_admin FROM users ORDER BY id')
rows = c.fetchall()

c.execute('SELECT COUNT(*) FROM users WHERE is_admin = 1')
adm_cnt = c.fetchone()[0]

c.execute('SELECT id, username FROM users ORDER BY id LIMIT 1')
first = c.fetchone()

conn.close()

with open('admin_status.txt', 'w', encoding='utf-8') as f:
    f.write(f'admin count={adm_cnt}\n')
    f.write('users:\n')
    for r in rows:
        f.write(str(r) + '\n')
    f.write('first user: ' + str(first) + '\n')

print('wrote admin_status.txt')
