import requests
from sqlalchemy import text
from database import engine, save

def fetch(url, lat, lon, fields):
    r = requests.get(url, params={"latitude": lat, "longitude": lon,
                     "timezone": "auto", "current": fields}, timeout=30)
    r.raise_for_status()
    return r.json()["current"]

def add_reading(city, lat, lon):
    w = fetch("https://api.open-meteo.com/v1/forecast", lat, lon,
              "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m")
    a = fetch("https://air-quality-api.open-meteo.com/v1/air-quality", lat, lon,
              "pm2_5,pm10,us_aqi")
    save({"city": city, "recorded_at": w["time"].replace("T", " "),
          "temperature": w["temperature_2m"], "humidity": w["relative_humidity_2m"],
          "precipitation": w["precipitation"], "wind_speed": w["wind_speed_10m"],
          "pm2_5": a["pm2_5"], "pm10": a["pm10"], "us_aqi": a["us_aqi"]})

if __name__ == "__main__":
    with engine.connect() as conn:
        cities = conn.execute(text("SELECT * FROM cities")).all()
    for c in cities:
        add_reading(c.name, c.latitude, c.longitude)
        print("Saved:", c.name)