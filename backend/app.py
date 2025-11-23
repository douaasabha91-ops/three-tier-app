# backend/app.py
from flask import Flask, jsonify
import os
import psycopg2
from psycopg2.extras import RealDictCursor

DB_HOST = os.environ.get("POSTGRES_HOST", "db")
DB_NAME = os.environ.get("POSTGRES_DB", "appdb")
DB_USER = os.environ.get("POSTGRES_USER", "appuser")
DB_PASS = os.environ.get("POSTGRES_PASSWORD", "apppassword")
DB_PORT = int(os.environ.get("POSTGRES_PORT", 5432))

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        port=DB_PORT
    )
    return conn

@app.route("/message")
def message():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT id, text FROM messages LIMIT 1;")
    row = cur.fetchone()
    cur.close()
    conn.close()
    if row:
        return jsonify({"id": row["id"], "text": row["text"]})
    else:
        return jsonify({"error": "no message found"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
