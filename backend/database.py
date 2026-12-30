import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

load_dotenv()
engine = create_engine(URL.create("mysql+pymysql", username="root", password=os.getenv("DB_PASSWORD"), host="localhost", database="weather_tracker"))

def save(row):
    cols = ", ".join(row)
    vals = ", ".join([f":{k}" for k in row])
    with engine.begin() as conn:
        conn.execute(text(f"INSERT IGNORE INTO readings ({cols}) VALUES ({vals})"), row)