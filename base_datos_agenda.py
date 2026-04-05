import sqlite3

def conectar():
    return sqlite3.connect("Agenda.db")

def crear_tabla():
    conexion= conectar()
    cursor= conexion.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS agenda(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        telefono INTEGER
        
    )        
                   
                   
    """)
    
    conexion.commit()
    conexion.close()