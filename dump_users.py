import sqlite3
conn = sqlite3.connect('users.db')
c = conn.cursor()
c.execute('SELECT id, username, is_admin FROM users')
rows = c.fetchall()
conn.close()
with open('user_dump.txt','w', encoding='utf-8') as f:
    for r in rows:
        f.write(str(r) + '\n')
print('dump complete')
