from flask import Flask, jsonify
import os
import psycopg2
from psycopg2.extras import RealDictCursor

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "messagesdb")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "postgres")
DB_PORT = int(os.getenv("DB_PORT", "5432"))

app = Flask(__name__)

def get_message():
    conn = psycopg2.connect(
        host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS, port=DB_PORT
    )
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT text FROM messages ORDER BY id ASC LIMIT 1;")
    row = cur.fetchone()
    cur.close()
    conn.close()
    return row["text"] if row else "No message found"

@app.route("/message")
def message():
    return jsonify({"message": get_message()})

@app.route("/health")
def health():
    try:
        conn = psycopg2.connect(
            host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS, port=DB_PORT
        )
        conn.close()
        return jsonify({"status": "ok"}), 200
    except Exception as e:
        return jsonify({"status": "error", "detail": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
