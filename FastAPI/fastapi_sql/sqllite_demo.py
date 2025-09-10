import sqlite3

conn = sqlite3.connect('test.db')
cursor = conn.cursor()

cursor.execute("SELECT name from  sqlite_master where type = 'table';")
tables = cursor.fetchall()


if tables:
    table_name = tables[0][0]
    cursor.execute(f"SELECT * FROM {table_name};")
    rows = cursor.fetchall()
    for row in rows:
        print(row)


conn.close()


