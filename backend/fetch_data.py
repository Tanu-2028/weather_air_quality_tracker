import requests
from database  import save

place = {"latitude": 28.84, "longitude": 78.77, "timezone": "Asia/Kolkata"}

def fetch(url, fields):
    r = requests.get(url, params={**place, "current": fields}, timeout=30)
    r.raise_for_status()
    return r.json()["current"]

weather = fetch("https://api.open-meteo.com/v1/forecast", "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m")
air = fetch("https://air-quality-api.open-meteo.com/v1/air-quality", "pm2_5,pm10,us_aqi")

row = {
    "city": "Moradabad",
    "recorded_at": weather["time"].replace("T", " "),
    "temperature": weather["temperature_2m"],
    "humidity": weather["relative_humidity_2m"],
    "precipitation": weather["precipitation"],
    "wind_speed": weather["wind_speed_10m"],
    "pm2_5": air["pm2_5"],
    "pm10": air["pm10"],
    "us_aqi": air["us_aqi"]
}
save(row)
print("Saved: ", row)