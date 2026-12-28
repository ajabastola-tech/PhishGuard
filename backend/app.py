
from flask import Flask, request, jsonify
from flask_cors import CORS
from scanner import scan_url

app = Flask(__name__)

CORS(app)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to PhishGuard API",
        "status": "running"
    })


@app.route("/api/scan", methods=["POST"])
def scan():
    data = request.get_json(silent=True)

    if not data or "url" not in data:
        return jsonify({
            "error": "Please provide a URL."
        }), 400

    result = scan_url(data["url"])

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
