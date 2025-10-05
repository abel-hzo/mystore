import sqlite3

# Conexion (Crea el archivo si no existe)
connection = sqlite3.connect("mystore/database/database.db")

# Cursor para ejecutar sentencias SQL
cursor = connection.cursor()

# Crear las tablas
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(30) NOT NULL,
        email VARACHAR(30) UNIQUE NOT NULL,
        birthday VARCHAR(20) NOT NULL,
        passw VARCHAR(20) NOT NULL         
    )
""")

# Guardar cambios
connection.commit()
connection.close()