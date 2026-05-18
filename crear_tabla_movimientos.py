import mysql.connector

config = {
    'user': 'root',
    'password': 'dishcc26',
    'host': '127.0.0.1',
    'database': 'bd_dish_inventario'
}

try:
    conexion = mysql.connector.connect(**config)
    cursor = conexion.cursor()
    
    # Esta tabla guardará el historial de quién usa las herramientas
    sql = """
    CREATE TABLE IF NOT EXISTS movimientos (
        id_movimiento INT AUTO_INCREMENT PRIMARY KEY,
        item_id INT,
        tipo_movimiento ENUM('ENTRADA', 'SALIDA'),
        persona_registro VARCHAR(100),
        fecha_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
        observaciones TEXT,
        FOREIGN KEY (item_id) REFERENCES inventario(Item)
    )
    """
    
    cursor.execute(sql)
    conexion.commit()
    print("✅ Tabla 'movimientos' creada con éxito para DISH.")

except mysql.connector.Error as err:
    print(f"❌ Error: {err}")
finally:
    if 'conexion' in locals() and conexion.is_connected():
        cursor.close()
        conexion.close()