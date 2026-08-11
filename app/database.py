import sqlite3

# Nombre del archivo donde se guardará toda la información en tu computadora
DB_NAME = "panaderia.db"

def obtener_conexion():
    """
    Esta función abre la puerta a la base de datos.
    La usaremos cada vez que queramos guardar o leer algo.
    """
    conexion = sqlite3.connect(DB_NAME)
    # Esto permite que los resultados se comporten como diccionarios, 
    # facilitando la conversión a JSON para el frontend
    conexion.row_factory = sqlite3.Row 
    return conexion

def crear_tabla():
    """
    Crea la tabla de productos con el esquema exacto que necesitas.
    Si el archivo panaderia.db no existe, SQLite lo crea automáticamente.
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    # Escribimos las instrucciones en SQL siguiendo tu orden estricto
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            categoria TEXT,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL,
            imagen TEXT
        )
    ''')

    # Tabla de clientes, siguiendo la misma lógica que la de productos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
            nombres TEXT NOT NULL,
            apellidos TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            telefono TEXT,
            foto_perfil TEXT,
            cliente_activo INTEGER NOT NULL DEFAULT 1
        )
    ''')
    
    conexion.commit()
    conexion.close()
    print("Base de datos y tablas verificadas correctamente.")