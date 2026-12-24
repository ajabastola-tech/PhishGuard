
from flask import Flask, jsonify, request
from flask_cors import CORS
from database import get_connection, create_table

app = Flask(__name__)
CORS(app)

create_table()


@app.route("/")
def home():
    return "Welcome to LocalFix Nepal Backend!"


@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "LocalFix backend is running!"
    })


@app.route("/api/reports", methods=["POST"])
def create_report():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Invalid JSON data"
        }), 400

    required_fields = [
        "title", "description", "category",
        "province", "district", "municipality", "ward"
    ]

    for field in required_fields:
        if not str(data.get(field, "")).strip():
            return jsonify({
                "status": "error",
                "message": f"{field} is required"
            }), 400

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO reports (
            title, description, category,
            province, district, municipality, ward
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        data["title"].strip(),
        data["description"].strip(),
        data["category"].strip(),
        data["province"].strip(),
        data["district"].strip(),
        data["municipality"].strip(),
        str(data["ward"]).strip()
    ))

    report_id = cursor.lastrowid
    connection.commit()
    connection.close()

    return jsonify({
        "status": "success",
        "message": "Problem report submitted successfully!",
        "report_id": report_id
    }), 201


@app.route("/api/reports", methods=["GET"])
def get_reports():
    connection = get_connection()
    connection.row_factory = __import__("sqlite3").Row

    cursor = connection.cursor()
    cursor.execute("SELECT * FROM reports ORDER BY id DESC")

    reports = [dict(row) for row in cursor.fetchall()]
    connection.close()

    return jsonify(reports)


if __name__ == "__main__":
    app.run(debug=True)
