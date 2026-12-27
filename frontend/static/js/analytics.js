/* Battery analytics page. */
(() => {
  "use strict";
  const { $ } = EV;
  const charts = {};
  let intents;

  async function refresh() {
    const [{ items }, data] = await Promise.all([EV.api("/battery/history?limit=600"), EV.api("/analytics")]);
    EV.fillChart(charts.soc, items, "battery_percentage");
    EV.fillChart(charts.range, items, "estimated_range");
    EV.fillChart(charts.speed, items, "speed");
    EV.fillChart(charts.temp, items, "temperature");
    Object.entries(data.battery).forEach(([key, value]) => { const n = $(`#m-${key}`); if (n) n.textContent = value ?? "–"; });
    $("#v-total").textContent = data.voice.total;
    $("#v-success").textContent = data.voice.success_rate === null ? "–" : Math.round(data.voice.success_rate * 100);
    intents.data.labels = Object.keys(data.voice.by_intent);
    intents.data.datasets[0].data = Object.values(data.voice.by_intent);
    intents.update();
  }

  EV.on("ready", () => {
    charts.soc = EV.lineChart($("#c-soc"), "#0e8a7e");
    charts.range = EV.lineChart($("#c-range"), "#0a6fb0");
    charts.speed = EV.lineChart($("#c-speed"), "#3c8d40", { beginAtZero: true });
    charts.temp = EV.lineChart($("#c-temp"), "#d9822b");
    intents = new Chart($("#c-intents"), {
      type: "bar",
      data: { labels: [], datasets: [{ data: [], backgroundColor: "#0a6fb0", borderRadius: 4 }] },
      options: { indexAxis: "y", responsive: true, maintainAspectRatio: false, animation: false, plugins: { legend: { display: false } },
        scales: { x: { ticks: { color: "#666f7a", precision: 0 }, grid: { color: "#e6e8ec" } }, y: { ticks: { color: "#2b2f33", autoSkip: false }, grid: { display: false } } } },
    });
    refresh();
    setInterval(refresh, 5000);
  });
})();
