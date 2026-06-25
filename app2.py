from flask import Flask, jsonify, request
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)

conexion = psycopg2.connect(
    host="localhost",
    database="sistema_crud",
    user="postgres",
    password="12345",
    port=5432
)

print("Conexión exitosa")

# Obtener todas las categorías
@app.route("/categorias", methods=['GET'])
def obtener_categorias():
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM categorias")

    datos = cursor.fetchall()

    categorias = []

    for categoria in datos:
        categorias.append({
            "id": categoria[0],
            "nombre_categoria": categoria[1]
        })

    cursor.close()

    return jsonify(categorias)

# Obtener una categoría por ID
@app.route("/categorias/<int:id>", methods=['GET'])
def obtener_categoria(id):
    cursor = conexion.cursor(cursor_factory=RealDictCursor)

    cursor.execute(
        "SELECT * FROM categorias WHERE id=%s",
        (id,)
    )

    datos = cursor.fetchone()

    cursor.close()

    return jsonify(datos)

# Crear una categoría
@app.route("/categorias", methods=['POST'])
def crear_categoria():
    datos = request.get_json()

    cursor = conexion.cursor()

    cursor.execute(
        "INSERT INTO categorias(nombre_categoria) VALUES (%s) RETURNING id",
        (datos['nombre_categoria'],)
    )

    nuevo_id = cursor.fetchone()[0]

    conexion.commit()

    cursor.close()

    return jsonify({
        "id": nuevo_id,
        "nombre_categoria": datos['nombre_categoria']
    }), 201

# Eliminar una categoría
@app.route("/categorias/<int:id>", methods=['DELETE'])
def eliminar_categoria(id):
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM categorias WHERE id=%s",
        (id,)
    )

    conexion.commit()

    cursor.close()

    return jsonify({
        "mensaje": "Categoría eliminada correctamente"
    })

if __name__ == "__main__":
    app.run(debug=True)