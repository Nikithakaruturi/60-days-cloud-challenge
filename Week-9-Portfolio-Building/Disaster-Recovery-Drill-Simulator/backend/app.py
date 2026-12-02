from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
from db import get_db_connection

app = Flask(__name__)
CORS(app)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Disaster Recovery Drill Simulator API is running"
    })


@app.route("/api/health", methods=["GET"])
def health():
    try:
        connection = get_db_connection()
        connection.close()

        return jsonify({
            "status": "healthy",
            "database": "connected"
        }), 200

    except Exception as error:
        return jsonify({
            "status": "unhealthy",
            "error": str(error)
        }), 500


@app.route("/api/drills", methods=["POST"])
def create_drill():
    data = request.get_json(silent=True) or {}

    drill_name = data.get("drill_name")
    failure_type = data.get("failure_type")

    if not drill_name or not failure_type:
        return jsonify({
            "error": "drill_name and failure_type are required"
        }), 400

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        query = """
            INSERT INTO drills (drill_name, failure_type, status)
            VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (drill_name, failure_type, "Created")
        )

        connection.commit()
        drill_id = cursor.lastrowid

        return jsonify({
            "message": "Disaster recovery drill created",
            "drill_id": drill_id,
            "status": "Created"
        }), 201

    finally:
        cursor.close()
        connection.close()


@app.route("/api/drills", methods=["GET"])
def get_drills():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM drills ORDER BY id DESC")
        drills = cursor.fetchall()

        return jsonify(drills), 200

    finally:
        cursor.close()
        connection.close()

@app.route("/api/drills/<int:drill_id>/simulate-failure", methods=["POST"])
def simulate_failure(drill_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT id, status FROM drills WHERE id = %s",
            (drill_id,)
        )

        drill = cursor.fetchone()

        if not drill:
            return jsonify({"error": "Drill not found"}), 404

        if drill[1] != "Created":
            return jsonify({
                "error": "Only newly created drills can simulate failure"
            }), 400

        cursor.execute(
            "UPDATE drills SET status = %s, started_at = NOW() WHERE id = %s",
            ("Failure Simulated", drill_id)
        )

        connection.commit()

        return jsonify({
            "message": "Failure simulated successfully",
            "drill_id": drill_id,
            "status": "Failure Simulated"
        }), 200

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
