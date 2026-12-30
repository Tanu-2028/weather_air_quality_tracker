from flask import Flask, jsonify
from sqlalchemy import text
from database import engine

app = Flask(__name__, static_folder="../frontend", static_url_path="")

def query(sql):
    with engine.connect() as conn:
        rows = [dict(r) for r in conn.execute(text(sql)).mappings()]
    for r in rows:
        r["recorded_at"] = str(r["recorded_at"])
    return rows

@app.route("/")
def home():
    return app.send_static_file("index.html")

@app.route("/api/latest")
def latest():
    return jsonify(query("SELECT * FROM readings ORDER BY recorded_at DESC LIMIT 1"))

@app.route("/api/history")
def history():
    return jsonify(query("SELECT * FROM readings ORDER BY recorded_at DESC LIMIT 48"))

if __name__ == "__main__":
    app.run(debug=True)