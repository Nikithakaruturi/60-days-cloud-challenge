import json
from pathlib import Path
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

@app.route("/api/drills/<int:drill_id>/backup", methods=["POST"])
def create_backup(drill_id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    backup_file = None

    try:
        cursor.execute(
            "SELECT * FROM drills WHERE id = %s",
            (drill_id,)
        )

        drill = cursor.fetchone()

        if not drill:
            return jsonify({"error": "Drill not found"}), 404

        backup_dir = Path(__file__).resolve().parent.parent / "backups"
        backup_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"drill_{drill_id}_{timestamp}.json"

        backup_file = backup_dir / backup_name

        with open(backup_file, "w") as file:
            json.dump(drill, file, indent=4, default=str)

        backup_path = f"backups/{backup_name}"

        cursor.execute(
            """
            INSERT INTO backups (drill_id, backup_name, backup_path)
            VALUES (%s, %s, %s)
            """,
            (drill_id, backup_name, backup_path)
        )

        connection.commit()

        return jsonify({
            "message": "Backup created successfully",
            "drill_id": drill_id,
            "backup_id": cursor.lastrowid,
            "backup_name": backup_name,
            "backup_path": backup_path
        }), 201

    finally:
        cursor.close()
        connection.close()

@app.route("/api/drills/<int:drill_id>/restore", methods=["POST"])
def restore_backup(drill_id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        # Find the latest backup for this drill
        cursor.execute(
            """
            SELECT * FROM backups
            WHERE drill_id = %s
            ORDER BY backup_time DESC, id DESC
            LIMIT 1
            """,
            (drill_id,)
        )
        backup = cursor.fetchone()

        if not backup:
            return jsonify({"error": "No backup found"}), 404

        # Locate and read the backup file
        project_dir = Path(__file__).resolve().parent.parent
        backup_dir = (project_dir / "backups").resolve()
        backup_file = (project_dir / backup["backup_path"]).resolve()

        if not backup_file.is_relative_to(backup_dir):
            return jsonify({"error": "Invalid backup path"}), 400

        if not backup_file.is_file():
            return jsonify({"error": "Backup file not found"}), 404

        with open(backup_file, "r") as file:
            saved_data = json.load(file)

        # Check the current drill and its failure start time
        cursor.execute(
            "SELECT * FROM drills WHERE id = %s",
            (drill_id,)
        )
        drill = cursor.fetchone()

        if not drill:
            return jsonify({"error": "Drill not found"}), 404

        if not drill["started_at"]:
            return jsonify({
                "error": "Simulate a failure before restoring"
            }), 400

        # Restore the saved drill details and calculate RTO/RPO
        cursor.execute(
            """
            UPDATE drills
            SET drill_name = %s,
                failure_type = %s,
                status = 'Recovered',
                completed_at = NOW(),
                rto_seconds = TIMESTAMPDIFF(SECOND, started_at, NOW()),
                rpo_seconds = GREATEST(
                    0,
                    TIMESTAMPDIFF(SECOND, %s, started_at)
                )
            WHERE id = %s
            """,
            (
                saved_data["drill_name"],
                saved_data["failure_type"],
                backup["backup_time"],
                drill_id
            )
        )

        connection.commit()

        cursor.execute(
            """
            SELECT id, status, completed_at, rto_seconds, rpo_seconds
            FROM drills
            WHERE id = %s
            """,
            (drill_id,)
        )
        result = cursor.fetchone()

        return jsonify({
            "message": "Drill restored successfully",
            "drill": result
        }), 200

    finally:
        cursor.close()
        connection.close()

@app.route("/api/drills/<int:drill_id>/restore", methods=["POST"])
def restore_drill(drill_id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM drills WHERE id = %s",
            (drill_id,)
        )
        drill = cursor.fetchone()

        if not drill:
            return jsonify({"error": "Drill not found"}), 404

        if not drill["started_at"]:
            return jsonify({
                "error": "Simulate failure before restoration"
            }), 400

        cursor.execute(
            """
            SELECT * FROM backups
            WHERE drill_id = %s
            ORDER BY backup_time DESC, id DESC
            LIMIT 1
            """,
            (drill_id,)
        )
        backup = cursor.fetchone()

        if not backup:
            return jsonify({"error": "No backup found"}), 404

        backup_dir = Path(__file__).resolve().parent.parent / "backups"
        backup_file = (backup_dir / backup["backup_name"]).resolve()

        if not backup_file.is_relative_to(backup_dir.resolve()):
            return jsonify({"error": "Invalid backup path"}), 400

        if not backup_file.exists():
            return jsonify({"error": "Backup file not found"}), 404

        with open(backup_file, "r") as file:
            backup_data = json.load(file)

        completed_at = datetime.now()

        rto_seconds = int(
            (completed_at - drill["started_at"]).total_seconds()
        )

        rpo_seconds = max(
            0,
            int((drill["started_at"] - backup["backup_time"]).total_seconds())
        )

        cursor.execute(
            """
            UPDATE drills
            SET drill_name = %s,
                failure_type = %s,
                status = 'Recovered',
                completed_at = %s,
                rto_seconds = %s,
                rpo_seconds = %s
            WHERE id = %s
            """,
            (
                backup_data["drill_name"],
                backup_data["failure_type"],
                completed_at,
                rto_seconds,
                rpo_seconds,
                drill_id
            )
        )

        connection.commit()

        return jsonify({
            "message": "Drill restored successfully",
            "drill_id": drill_id,
            "status": "Recovered",
            "rto_seconds": rto_seconds,
            "rpo_seconds": rpo_seconds
        }), 200

    finally:
        cursor.close()
        connection.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
