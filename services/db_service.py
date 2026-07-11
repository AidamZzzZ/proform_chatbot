import sqlite3
import os
from datetime import datetime

DB_PATH = 'data/clientes.db'

def init_db():
    """Inicializa la base de datos y crea la tabla si no existe."""
    if not os.path.exists('data'):
        os.makedirs('data')
        
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            ci_rif TEXT,
            domicilio TEXT,
            correo TEXT,
            telefono TEXT,
            modelo TEXT,
            tipo_proforma TEXT,
            fecha_creacion DATETIME
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Base de datos inicializada correctamente.")

def guardar_cliente(user_data):
    """Guarda los datos del cliente en la base de datos."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO clientes (
                nombre, ci_rif, domicilio, correo, telefono, modelo, tipo_proforma, fecha_creacion
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            user_data.get('nombre', ''),
            user_data.get('ci_rif', ''),
            user_data.get('domicilio', ''),
            user_data.get('correo', ''),
            user_data.get('telefono', ''),
            user_data.get('modelo', ''),
            user_data.get('tipo_proforma', 'completa'),
            datetime.now()
        ))
        
        conn.commit()
        conn.close()
        print("✅ Cliente guardado en la base de datos.")
    except Exception as e:
        print(f"❌ Error al guardar en base de datos: {e}")
