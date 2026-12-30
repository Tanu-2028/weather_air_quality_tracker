CREATE DATABASE IF NOT EXISTS weather_tracker;
USE weather_tracker;
CREATE TABLE IF NOT EXISTS readings(
id INT AUTO_INCREMENT PRIMARY KEY,
city VARCHAR(50), recorded_at DATETIME,
temperature FLOAT, humidity FLOAT,
precipitation FLOAT, wind_speed FLOAT,
pm2_5 FLOAT, pm10 FLOAT, us_aqi INT,
UNIQUE (city, recorded_at)
);