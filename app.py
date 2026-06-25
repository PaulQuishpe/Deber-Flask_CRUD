from flask import Flask, jsonify, request
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

# Conexión a la base de datos
conexion = psycopg2.connect(
    host="localhost",
    database="sistema_crud",
    user="postgres",
    password="12345",
    port=5432
)

print("Conexion exitosa")

# Obtener todos los productos
@app.route("/productos", methods=['GET'])
def obtener_productos():
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")

    datos = cursor.fetchall()

    productos = []

    for producto in datos:
        productos.append({
            "id": producto[0],
            "nombre_producto": producto[1]
        })

    cursor.close()

    return jsonify(productos)

# Obtener un producto por ID
@app.route("/productos/<int:id>", methods=['GET'])
def obtener_producto(id):
    cursor = conexion.cursor(cursor_factory=RealDictCursor)

    cursor.execute(
        "SELECT * FROM productos WHERE id=%s",
        (id,)
    )

    datos = cursor.fetchone()

    cursor.close()

    return jsonify(datos)

# Crear un producto
@app.route("/productos", methods=['POST'])
def crear_producto():
    datos = request.get_json()

    cursor = conexion.cursor()

    cursor.execute(
        "INSERT INTO productos(nombre_producto) VALUES (%s) RETURNING id",
        (datos['nombre_producto'],)
    )

    nuevo_id = cursor.fetchone()[0]

    conexion.commit()

    cursor.close()

    return jsonify({
        'id': nuevo_id,
        'nombre_producto': datos['nombre_producto']
    }), 201

# Eliminar un producto
@app.route("/productos/<int:id>", methods=['DELETE'])
def eliminar_producto(id):
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM productos WHERE id=%s",
        (id,)
    )

    conexion.commit()

    cursor.close()

    return jsonify({
        "mensaje": "Producto eliminado correctamente"
    })

if __name__ == "__main__":
    app.run(debug=True)