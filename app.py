
from flask import Flask, jsonify, Response
from flask_cors import CORS
from config import MONGO_URI, DEBUG, HOST, PORT
from models.overlay_model import init_db
from routes.overlay import overlay_bp
import requests

app = Flask(__name__)
app.config["MONGO_URI"] = MONGO_URI
CORS(app)


init_db(app)
app.register_blueprint(overlay_bp, url_prefix="/api/overlays")

@app.route("/")
def home():
    return jsonify({"message": "Livestream Overlay API running"}), 200


@app.route("/api/stream")
def stream_proxy():
    stream_url = "https://rtsp.me/abcd1234.m3u8"
    try:
        response = requests.get(stream_url, stream=True)
        if response.status_code != 200:
            return jsonify({"error": "Failed to fetch stream"}), response.status_code
        return Response(response.content, mimetype="application/vnd.apple.mpegurl")
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=DEBUG)

