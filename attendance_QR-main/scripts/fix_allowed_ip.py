import sqlite3
import socket

# detect local LAN IP
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
try:
    s.connect(('8.8.8.8', 80))
    local_ip = s.getsockname()[0]
finally:
    s.close()

prefix = '.'.join(local_ip.split('.')[:3])
print('Detected local IP:', local_ip, 'prefix:', prefix)

db = sqlite3.connect('attendance.db')
cur = db.cursor()
cur.execute("SELECT id, allowed_ip FROM sessions WHERE allowed_ip LIKE '127.%'")
rows = cur.fetchall()
print('Sessions to update:', rows)
for r in rows:
    sid = r[0]
    cur.execute("UPDATE sessions SET allowed_ip = ? WHERE id = ?", (prefix, sid))
    print('Updated session', sid, '->', prefix)

db.commit()
db.close()
print('Done')
