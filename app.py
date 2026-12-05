from flask import Flask, request, jsonify, render_template
from datetime import datetime, timezone

app = Flask(__name__)

# Ultima lectura del sensor (suficiente para un panel informativo)
estado = {
    "ultima_distancia_cm": None,
    "ultimo_dispositivo": None,
    "ultima_actualizacion": None,
    "limite_cm": 20.0,
}


def ahora_iso():
    return datetime.now(timezone.utc).isoformat()


@app.get("/")
def index():
    return render_template("index.html")


# ---------- Sensor: ESP32 -> Servidor ----------

@app.post("/api/distancia")
def post_distancia():
    data = request.get_json(force=True, silent=True) or {}
    try:
        distancia = float(data.get("distancia_cm"))
    except (TypeError, ValueError):
        return jsonify({"error": "distancia_cm debe ser numero"}), 400
    if not (0 <= distancia <= 500):
        return jsonify({"error": "distancia_cm fuera de rango 0-500"}), 400

    dispositivo = str(data.get("dispositivo", "esp32"))
    registro = {
        "distancia_cm": round(distancia, 1),
        "dispositivo": dispositivo,
        "timestamp": ahora_iso(),
    }
    estado["ultima_distancia_cm"] = registro["distancia_cm"]
    estado["ultimo_dispositivo"] = dispositivo
    estado["ultima_actualizacion"] = registro["timestamp"]
    return jsonify(registro), 201


@app.get("/api/distancia")
def get_distancia():
    return jsonify({
        "distancia_cm": estado["ultima_distancia_cm"],
        "dispositivo": estado["ultimo_dispositivo"],
        "timestamp": estado["ultima_actualizacion"],
        "limite_cm": estado["limite_cm"],
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
