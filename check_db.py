import sqlite3
import os

print(os.path.abspath('site.db'))

conn = sqlite3.connect('site.db')

tables = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
).fetchall()

print('Tables:', tables)

if 'inquiries' in [t[0] for t in tables]:

    rows = conn.execute(
        'SELECT * FROM inquiries'
    ).fetchall()

    print('\nRows:\n')

    for row in rows:
        print(row)

else:
    print('No inquiries table found.')

conn.close()