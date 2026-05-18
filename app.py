# ==========================================
# BLOQUE 1: IMPORTACIONES Y CONFIGURACIÓN
# ==========================================
from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import mysql.connector
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Configuración de carpetas y seguridad
UPLOAD_FOLDER = 'documentos'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
ADMIN_PIN = "2026"

# Crear la carpeta documentos si no existe
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def obtener_conexion():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="dishcc26",
        database="bd_dish_inventario"
    )

# ==========================================
# BLOQUE 2: RUTA PRINCIPAL (EL HOME)
# ==========================================
@app.route('/')
def home():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    # Añadimos 'manual' al final de la consulta
    cursor.execute("""
        SELECT Item, descripcion, referencia, codigo_interno, ubicacion, 
               ficha_tecnica, mantenimiento_pdf, manual 
        FROM inventario
    """)
    mis_herramientas = cursor.fetchall()
    conexion.close()
    return render_template('index.html', herramientas=mis_herramientas)

# ==========================================
# BLOQUE 3: GESTIÓN DE SUBIDAS (PDF)
# ==========================================
@app.route('/subir/<int:id_item>')
def subir_vista(id_item):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT Item, descripcion FROM inventario WHERE Item = %s", (id_item,))
    herramienta = cursor.fetchone()
    conexion.close()
    return render_template('subir_archivo.html', herramienta=herramienta)

@app.route('/procesar_subida/<int:id_item>', methods=['POST'])
def procesar_subida(id_item):
    pin_ingresado = request.form['pin']
    if pin_ingresado != ADMIN_PIN:
        return "❌ PIN incorrecto"

    tipo_doc = request.form['tipo_doc'] 
    archivo = request.files['archivo']

    if archivo and archivo.filename.endswith('.pdf'):
        nombre_archivo = secure_filename(f"item_{id_item}_{tipo_doc}.pdf")
        archivo.save(os.path.join(app.config['UPLOAD_FOLDER'], nombre_archivo))

        conexion = obtener_conexion()
        cursor = conexion.cursor()
        # Actualizamos la columna específica (ficha_tecnica o mantenimiento_pdf)
        sql = f"UPDATE inventario SET {tipo_doc} = %s WHERE Item = %s"
        cursor.execute(sql, (nombre_archivo, id_item))
        conexion.commit()
        conexion.close()
        return redirect(url_for('home'))
    return "❌ Error en archivo"

# ==========================================
# BLOQUE 4: DESCARGA Y OTROS (AGREGAR/ELIMINAR)
# ==========================================
@app.route('/documentos/<filename>')
def descargar_archivo(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# Aquí irían tus rutas de @app.route('/agregar') y @app.route('/eliminar')...

if __name__ == '__main__':
    app.run(debug=True)