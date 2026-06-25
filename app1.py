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

print("Conexión exitosa")

# Obtener todos los usuarios
@app.route("/usuarios", methods=['GET'])
def obtener_usuarios():
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM usuarios")

    datos = cursor.fetchall()

    usuarios = []

    for usuario in datos:
        usuarios.append({
            "id": usuario[0],
            "correo_electronico": usuario[1]
        })

    cursor.close()

    return jsonify(usuarios)

# Obtener un usuario por ID
@app.route("/usuarios/<int:id>", methods=['GET'])
def obtener_usuario(id):
    cursor = conexion.cursor(cursor_factory=RealDictCursor)

    cursor.execute(
        "SELECT * FROM usuarios WHERE id=%s",
        (id,)
    )

    datos = cursor.fetchone()

    cursor.close()

    return jsonify(datos)

# Crear un usuario
@app.route("/usuarios", methods=['POST'])
def crear_usuario():
    datos = request.get_json()

    cursor = conexion.cursor()

    cursor.execute(
        "INSERT INTO usuarios(correo_electronico) VALUES (%s) RETURNING id",
        (datos['correo_electronico'],)
    )

    nuevo_id = cursor.fetchone()[0]

    conexion.commit()

    cursor.close()

    return jsonify({
        "id": nuevo_id,
        "correo_electronico": datos['correo_electronico']
    }), 201

# Eliminar un usuario
@app.route("/usuarios/<int:id>", methods=['DELETE'])
def eliminar_usuario(id):
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM usuarios WHERE id=%s",
        (id,)
    )

    conexion.commit()

    cursor.close()

    return jsonify({
        "mensaje": "Usuario eliminado correctamente"
    })

if __name__ == "__main__":
    app.run(debug=True)