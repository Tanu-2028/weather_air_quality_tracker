import requests
from flask import Flask, jsonify, request
from sqlalchemy import text
from database import engine
from fetch_data import add_reading

app = Flask(__name__, static_folder="../frontend", static_url_path="")

def query(sql, params=None):
    with engine.connect() as conn:
        rows = [dict(r) for r in conn.execute(text(sql), params or {}).mappings()]
    for r in rows:
        r["recorded_at"] = str(r["recorded_at"])
    return rows

@app.route("/")
def home():
    return app.send_static_file("index.html")

@app.route("/api/history")
def history():
    city = request.args.get("city", "Moradabad, IN")
    return jsonify(query("SELECT * FROM readings WHERE city = :c "
                         "ORDER BY recorded_at DESC LIMIT 48", {"c": city}))

@app.route("/api/search")
def search():
    r = requests.get("https://geocoding-api.open-meteo.com/v1/search",
                     params={"name": request.args.get("name", ""), "count": 1}, timeout=30)
    results = r.json().get("results")
    if not results:
        return jsonify({"error": "City not found"}), 404
    p = results[0]
    city = f"{p['name']}, {p.get('country_code', '')}"[:50]
    with engine.begin() as conn:
        conn.execute(text("INSERT IGNORE INTO cities VALUES (:n, :a, :o)"),
                     {"n": city, "a": p["latitude"], "o": p["longitude"]})
    add_reading(city, p["latitude"], p["longitude"])
    return jsonify({"city": city})

if __name__ == "__main__":
    app.run(debug=True)