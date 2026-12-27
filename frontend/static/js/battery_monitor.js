/* Shared Chart.js line-chart factory for battery telemetry. */
(() => {
  "use strict";
  EV.lineChart = (canvas, color, extra = {}) => new Chart(canvas, {
    type: "line",
    data: { labels: [], datasets: [{ data: [], borderColor: color, backgroundColor: `${color}22`, fill: true, borderWidth: 2, pointRadius: 0, tension: 0.25 }] },
    options: {
      responsive: true, maintainAspectRatio: false, animation: false,
      interaction: { mode: "index", intersect: false },
      plugins: { legend: { display: false } },
      scales: {
        x: { ticks: { color: "#666f7a", maxTicksLimit: 7 }, grid: { display: false }, title: { display: true, text: "min", color: "#666f7a" } },
        y: { ticks: { color: "#666f7a" }, grid: { color: "#e6e8ec" }, ...extra },
      },
    },
  });
  EV.fillChart = (chart, items, key) => {
    chart.data.labels = items.map((s) => (s.sim_time_s / 60).toFixed(1));
    chart.data.datasets[0].data = items.map((s) => s[key]);
    chart.update();
  };
})();
