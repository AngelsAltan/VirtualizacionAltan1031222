from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient
from bson import ObjectId
import os

app = Flask(__name__)
CORS(app)

MONGO_URI = (
    f"mongodb://{os.environ.get('MONGO_USER')}:{os.environ.get('MONGO_PASS')}"
    f"@mongo:27017/{os.environ.get('MONGO_DB')}?authSource=admin"
)

client     = MongoClient(MONGO_URI)
db         = client[os.environ.get('MONGO_DB')]
juegos     = db['juegos']
alquileres = db['alquileres']

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})

@app.route('/api/juegos', methods=['GET'])
def get_juegos():
    lista = list(juegos.find())
    for j in lista:
        j['_id'] = str(j['_id'])
    return jsonify(lista)

@app.route('/api/alquileres', methods=['POST'])
def crear_alquiler():
    data = request.get_json()
    if not data or 'juego_id' not in data or 'cliente' not in data:
        return jsonify({"error": "Datos incompletos"}), 400

    juego = juegos.find_one({"_id": ObjectId(data['juego_id'])})
    if not juego:
        return jsonify({"error": "Juego no encontrado"}), 404
    if not juego.get('disponible'):
        return jsonify({"error": "Juego no disponible"}), 400

    juegos.update_one(
        {"_id": ObjectId(data['juego_id'])},
        {"$set": {"disponible": False}}
    )

    alquileres.insert_one({
        "juego_id": data['juego_id'],
        "titulo":   data['titulo'],
        "cliente":  data['cliente'],
        "dias":     data['dias'],
        "total":    data['total']
    })

    return jsonify({"mensaje": f"¡Alquiler confirmado! Que disfrutes {data['titulo']} 🎮"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)