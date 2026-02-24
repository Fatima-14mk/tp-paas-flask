import os
from flask import Flask, jsonify, request

app = Flask(__name__)

# Route GET simple
@app.route('/')
def home():
    return "Hello World from Render Etudiant!"

# Route GET qui renvoie JSON
@app.route('/api/data')
def data():
    return jsonify({"message": "Exemple de JSON via un PaaS"})

# Route POST pour recevoir JSON
@app.route('/api/postdata', methods=['POST'])
def post_data():
    try:
        # Récupérer le JSON envoyé par le client
        data = request.get_json()

        # Vérifier si le JSON est valide
        if not data:
            return jsonify({"error": "JSON invalide ou manquant"}), 400

        # Répondre avec le JSON reçu
        return jsonify({"received": data}), 200

    except Exception as e:
        # Gestion d'erreurs inattendues
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)