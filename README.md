# Automated Weather & Air Quality Tracker

Collects weather and air quality data for any searched city every hour, stores it in MySQL and shows it on a web dashboard.

## Features
- Automated hourly data collection (Windows Task Scheduler)
- Flask REST API
- Dashboard with live cards, AQI alert and history chart

## Tech Stack
Python, Flask, MySQL, SQLAlchemy, HTML, CSS, JavaScript, Chart.js

## How to Run
1. Run `sql/schema.sql` in MySQL.
2. Create a `.env` file containing `DB_PASSWORD=your_password`.
3. `pip install -r requirements.txt`
4. `python backend/fetch_data.py`
5. `python backend/app.py`, then open `http://127.0.0.1:5000`

## Data Source
Weather data by [Open-Meteo.com](https://open-meteo.com/)

## Planned
Azure deployment and Power BI report