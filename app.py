from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Microservicio funcionando 🛰️"})

@app.route("/sumar", methods=["POST"])
def sumar():
    data = request.get_json()
    a = data.get("a")
    b = data.get("b")
    return jsonify({"resultado": a + b})

if __name__ == "__main__":
    # Render/Railway asignan PORT automáticamente
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
