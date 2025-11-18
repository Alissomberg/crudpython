import sqlite3 as lite

con = lite.connect('dados.db')

with con:
    cur = con.cursor()
    cur.execute('CREATE TABLE biblioteca(id INTEGER PRIMARY KEY AUTOINCREMENT, titulo TEXT, autor TEXT, ano TEXT)')