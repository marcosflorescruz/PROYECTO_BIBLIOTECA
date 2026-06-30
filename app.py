from flask import Flask, jsonify, request

app = Flask(__name__)

# Repositorio empora de datos
# Esto no representa persistencia de datos
libros = {
    101: {"id": 101, "titulo": "Clean Code", "autor": "Robert C. Martin","disponible": True},
    102: {"id": 102, "titulo": "Python Crash", "autor": "Eric Matthes","disponible": True},
    103: {"id": 103, "titulo": "Architecture Patterns", "autor": "GoF","disponible": False},
}

@app.get("/") # GET 127.0.0.1:5000
def inicio():
    return jsonify(
        {
            "mensaje": "API REST de Biblioteca Universitaria",
            "versión": "1.0",
            "endpoints": [
                "GET /libros", # Muestra todos los libros
                "GET /libros/<id>", # Información de un libro
                "POST /libros", # Crear un nuevo libro
                "PUT /libros/<cid>", #Modificar la disponibilidad
                "DELETE /libros/<cid>" # Borrar un libro
            ]
        }
    )

if __name__ == "__main__":
    app.run(debug = True)