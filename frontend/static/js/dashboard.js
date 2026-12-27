/* Polls /api/dashboard and updates whichever readouts the page contains. */
(() => {
  "use strict";
  const { $ } = EV;
  let trend = null;
  let last = null;
  const set = (selector, value) => { const n = $(selector); if (n) n.textContent = value; };
  const gauge = (selector, percent, level = "") => {
    const n = $(selector);
    if (!n) return;
    n.querySelector(".value").style.strokeDasharray = `${Math.min(100, Math.max(0, percent)) * 0.75} 100`;
    n.classList.toggle("low", level === "low");
    n.classList.toggle("critical", level === "critical");
  };

  function render({ vehicle, battery, alerts }) {
    const mph = EV.settings.speed_unit === "mph";
    const speed = vehicle.speed_kmh * (mph ? 0.621371 : 1);
    const pct = battery.percentage;
    set("#battery-pct", Math.round(pct));
    set("#battery-kwh", battery.remaining_kwh.toFixed(1));
    set("#range", Math.round(battery.estimated_range_km));
    set("#speed", Math.round(speed));
    set("#speed-unit", mph ? "mph" : "km/h");
    set("#temperature", vehicle.temperature_c.toFixed(1));
    set("#odometer", vehicle.odometer_km.toFixed(1));
    set("#status", EV.t(`state.${vehicle.status}`));
    set("#lights", EV.t(vehicle.headlights_on ? "state.on" : "state.off"));
    set("#mode", EV.t(`mode.${vehicle.drive_mode}`));
    gauge("#battery-gauge", pct, pct < EV.settings.critical_battery_threshold ? "critical" : pct < EV.settings.low_battery_threshold ? "low" : "");
    gauge("#speed-gauge", (vehicle.speed_kmh / 140) * 100);
    document.body.classList.toggle("lights-on", vehicle.headlights_on);
    document.querySelectorAll("[data-mode]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.mode === vehicle.drive_mode)));
    EV.emit("alerts", alerts);
  }

  EV.refresh = async () => {
    try {
      last = await EV.api(`/dashboard?lang=${EV.lang}`);
      render(last);
      if (trend) EV.fillChart(trend, (await EV.api("/battery/history")).items, "battery_percentage");
    } catch (error) { console.warn("Dashboard refresh failed:", error.message); }
  };

  EV.on("ready", () => {
    if ($("#trend")) trend = EV.lineChart($("#trend"), "#0e8a7e");
    EV.refresh();
    setInterval(() => { if (!document.hidden) EV.refresh(); }, 2000);
  });
  EV.on("language", () => { if (last) EV.refresh(); });
  EV.on("command", () => EV.refresh());
})();
