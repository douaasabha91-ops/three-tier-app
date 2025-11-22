import os
import psycopg2
from flask import Flask, jsonify
from flask import Response

DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "appdb")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "apppassword")

app = Flask(__name__)

def get_connection():
    return psycopg2.connect(
        host=DB_HOST, port=DB_PORT,
        dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD
    )

@app.route("/health")
def health():
    return Response("OK", status=200)

@app.route("/message")
def message():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT text FROM messages ORDER BY id ASC LIMIT 1;")
        row = cur.fetchone()
        cur.close()
        conn.close()

        if row:
            return jsonify({"text": row[0]})
        else:
            return jsonify({"text": "No message found."})
    except Exception as e:
        return jsonify({"error": str(e)}), 500