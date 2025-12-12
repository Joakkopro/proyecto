import sqlite3

# conectar a base de dato o crear :)
conexion = sqlite3.connect("registros.db")
cursor = conexion.cursor()

# crear tabla xd
cursor.execute("""
CREATE TABLE IF NOT EXISTS personas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    ubicacion TEXT NOT NULL,
    descripcion TEXT CHECK (LENGTH(descripcion) >= 140)
)
""")

conexion.commit()
conexion.close()

print("base de datos y tabla creadas.")
