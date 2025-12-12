import sqlite3
con = sqlite3.connect("registros.db")
cur = con.cursor()
cur.execute("SELECT id, nombre, ubicacion, substr(descripcion,1,200) FROM personas ORDER BY id DESC")
for row in cur.fetchall():
    print(row)
con.close()
