import sqlite3

conn = sqlite3.connect("lofratom.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS productos (

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    precio INTEGER,
    stock INTEGER,
    marca TEXT,
    talle TEXT,
    imagen TEXT
)
""")

conn.commit()