import mysql.connector

try:
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="dishcc26",
        database="bd_dish_inventario"
    )
    cursor = conexion.cursor()

    print("Conectado. Agregando columnas...")

    # Ejecutamos las tres de una vez
    comandos = [
        "ALTER TABLE inventario ADD COLUMN ficha_tecnica VARCHAR(255) DEFAULT NULL",
        "ALTER TABLE inventario ADD COLUMN mantenimiento_pdf VARCHAR(255) DEFAULT NULL",
        "ALTER TABLE inventario ADD COLUMN manual VARCHAR(255) DEFAULT NULL"
    ]

    for sql in comandos:
        try:
            cursor.execute(sql)
            print(f"✅ Comando ejecutado: {sql[:30]}...")
        except:
            print(f"⚠️ La columna ya existía o hubo un error menor.")

    conexion.commit()
    conexion.close()
    print("\nPROCESO TERMINADO. Ya puedes cerrar este archivo.")

except Exception as e:
    print(f"❌ Error de conexión: {e}")