import sqlite3
import json
import sys

db = sqlite3.connect('attendance.db')
db.row_factory = sqlite3.Row
try:
    rows = db.execute('SELECT id, class_name, allowed_ip, token, is_open FROM sessions ORDER BY id DESC LIMIT 10').fetchall()
    print(json.dumps([dict(r) for r in rows], indent=2))
except Exception as e:
    print('ERROR', e)
    sys.exit(1)
finally:
    db.close()
