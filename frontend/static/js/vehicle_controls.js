/* Buttons on the vehicle controls page. */
(() => {
  "use strict";
  const post = async (path, body) => {
    try { await EV.api(path, { method: "POST", body }); await EV.refresh(); }
    catch (error) { EV.toast(error.message, "error"); }
  };
  EV.on("ready", () => {
    document.querySelectorAll("[data-lights]").forEach((b) => b.addEventListener("click", () => post("/vehicle/headlights", { on: b.dataset.lights === "on" })));
    document.querySelectorAll("[data-mode]").forEach((b) => b.addEventListener("click", () => post("/vehicle/mode", { mode: b.dataset.mode })));
    document.querySelectorAll("[data-sim]").forEach((b) => b.addEventListener("click", () => post(`/simulation/${b.dataset.sim}`)));
    const load = () => post("/simulation/reset", { scenario: EV.$("#scenario").value });
    EV.$("#load-scenario")?.addEventListener("click", load);
    EV.$("#scenario[data-autoload]")?.addEventListener("change", load);
  });
})();
