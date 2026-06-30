from flask import Flask, jsonify, request

app = Flask(__name__)

# Repositorio empora de datos
# Esto no representa persistencia de datos
libros = {
    101: {"id": 101, "titulo": "Clean Code", "autor": "Robert C. Martin","disponible": True},
    102: {"id": 102, "titulo": "Python Crash Course", "autor": "Eric Matthes","disponible": True},
    103: {"id": 103, "titulo": "Design Patterns", "autor": "GoF","disponible": False},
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
    
@app.get("/libros")
def obtener_libros():
    return jsonify(list(libros.values()))

@app.get("/libros/<int:id>")
def obtener_libro_especifico(id):
    libro = libros.get(id) # libro es la porción de libros al hacer esta variable
    
    if libro:
        return jsonify(libro)
    return jsonify({"error": "Libro no encontrado"}), 404

@app.post("/libros")
def agregar_libro():
    datos = request.get_json() 
    
    if not datos:
        return jsonify({"error": "Debe enviar información"}), 404
    if "titulo" not in datos or "autor" not in datos or "disponible" not in datos:
        return jsonify({"error": "Los campos son requeridos"}), 400
    
    nuevo_id = max(libros.key()) + 1
    
    libros[nuevo_id] = {
        "id": nuevo_id,
        "titulo": datos["titulo"],
        "autor" : datos["autor"],
        "disponible" : datos["disponible"]
    }
    return jsonify({libros[nuevo_id]}), 201

if __name__ == "__main__":
    app.run(debug = True)