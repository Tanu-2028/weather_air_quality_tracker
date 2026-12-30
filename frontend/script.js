let chart;

async function load(city = "Moradabad, IN") {
  const rows = await (await fetch("/api/history?city=" + encodeURIComponent(city))).json();
  if (!rows.length) return;
  const d = rows[0];
  document.getElementById("updated").textContent = `${d.city} | ${d.recorded_at}`;

  const items = [["Temperature", d.temperature + " °C"], ["Humidity", d.humidity + " %"],
    ["Wind", d.wind_speed + " km/h"], ["PM2.5", d.pm2_5], ["PM10", d.pm10], ["US AQI", d.us_aqi]];
  document.getElementById("cards").innerHTML =
    items.map(([name, value]) => `<div class="card">${name}<b>${value}</b></div>`).join("");

  const levels = [[50, "Good", "#c8f7c5"], [100, "Moderate", "#fff3b0"],
    [150, "Unhealthy for sensitive groups", "#ffd8a8"], [200, "Unhealthy", "#ffb3b3"],
    [300, "Very unhealthy", "#e0bbff"], [Infinity, "Hazardous", "#d9a0a0"]];
  const [, label, color] = levels.find(l => d.us_aqi <= l[0]);
  const box = document.getElementById("alert");
  box.textContent = "Air quality: " + label;
  box.style.background = color;

  const old = rows.reverse();
  chart?.destroy();
  chart = new Chart(document.getElementById("chart"), {
    type: "line",
    data: {
      labels: old.map(r => r.recorded_at.slice(5, 16)),
      datasets: [{ label: "US AQI", data: old.map(r => r.us_aqi) },
                 { label: "Temperature (°C)", data: old.map(r => r.temperature) }]
    }
  });
}

document.getElementById("search").onclick = async () => {
  const name = document.getElementById("city").value.trim();
  if (!name) return;
  const res = await fetch("/api/search?name=" + encodeURIComponent(name));
  const data = await res.json();
  if (res.ok) load(data.city);
  else alert(data.error);
};

load();