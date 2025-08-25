from flask import Flask, request, jsonify
import time
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)

@app.route('/ingest', methods=['POST'])
def ingest_data():
    data = request.json
    timestamp = time.time()
    print(f"[{timestamp}] Recebido: {data}")
    return jsonify({"status": "ok", "timestamp": timestamp})

@app.route('/ping', methods=['GET'])
def ping():
    return jsonify({"msg": "Controller ativo"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
