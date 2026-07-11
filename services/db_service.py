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
            stock TEXT,
            modelo TEXT,
            color TEXT,
            ano TEXT,
            serial_motor TEXT,
            serial_carroceria TEXT,
            placa TEXT,
            precio_vehiculo TEXT,
            certificado TEXT,
            costo_placa TEXT,
            traslado TEXT,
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
                nombre, ci_rif, domicilio, correo, telefono, stock, modelo, color, ano, serial_motor, serial_carroceria, placa, precio_vehiculo, certificado, costo_placa, traslado, tipo_proforma, fecha_creacion
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            user_data.get('nombre', ''),
            user_data.get('ci_rif', ''),
            user_data.get('domicilio', ''),
            user_data.get('correo', ''),
            user_data.get('telefono', ''),
            user_data.get('stock', ''),
            user_data.get('modelo', ''),
            user_data.get('color', ''),
            user_data.get('ano', ''),
            user_data.get('serial_motor', ''),
            user_data.get('serial_carroceria', ''),
            user_data.get('placa', ''),
            user_data.get('precio_vehiculo', ''),
            user_data.get('certificado', ''),
            user_data.get('costo_placa', ''),
            user_data.get('traslado', ''),
            user_data.get('tipo_proforma', 'completa'),
            datetime.now()
        ))
        
        conn.commit()
        conn.close()
        print("✅ Cliente guardado en la base de datos.")
    except Exception as e:
        print(f"❌ Error al guardar en base de datos: {e}")
