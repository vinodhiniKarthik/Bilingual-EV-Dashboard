/* Toasts, alert polling and the alerts / history / settings pages. */
(() => {
  "use strict";
  const { $, el } = EV;
  EV.toast = (message, kind = "info") => {
    const toast = el("div", message, `toast ${kind}`);
    $("#toasts").append(toast);
    setTimeout(() => toast.remove(), 4500);
  };

  const seen = new Set();
  let primed = false;
  EV.on("alerts", (alerts) => {
    let fresh = false;
    alerts.forEach((a) => {
      if (!seen.has(a.id) && primed) { EV.toast(a.message, a.severity); fresh = true; }
      seen.add(a.id);
    });
    primed = true;
    if (fresh) new Audio("/static/assets/sounds/alert.wav").play().catch(() => {});
    const list = $("#alert-list");
    if (!list) return;
    list.replaceChildren(...alerts.map((a) => el("li", a.message, a.severity)));
    if (!alerts.length) list.append(el("li", EV.t("dash.noalerts"), "none"));
  });

  async function renderAlerts() {
    const body = $("#alert-rows");
    if (!body) return;
    const { items } = await EV.api(`/alerts?lang=${EV.lang}`);
    body.replaceChildren(...items.map((a) => {
      const row = el("tr");
      const level = el("td");
      level.append(el("span", EV.t(`sev.${a.severity}`), `tag ${a.severity}`));
      row.append(el("td", EV.time(a.created_at)), level, el("td", a.message), el("td", EV.t(a.active ? "al.active" : "al.done")));
      return row;
    }));
    $("#alerts-empty").hidden = items.length > 0;
  }

  async function renderHistory() {
    const body = $("#history-rows");
    if (!body) return;
    const { items } = await EV.api("/voice/history?limit=100");
    body.replaceChildren(...items.map((c) => {
      const row = el("tr");
      const status = el("td");
      status.append(el("span", c.execution_status, `tag ${c.execution_status}`));
      row.append(el("td", EV.time(c.timestamp)), el("td", c.recognized_text), el("td", c.detected_intent), status, el("td", c.response));
      return row;
    }));
    $("#history-empty").hidden = items.length > 0;
  }

  function fillSettings(form, settings) {
    Object.entries(settings).forEach(([key, value]) => {
      const field = form.elements[key];
      if (!field) return;
      if (field.type === "checkbox") field.checked = value;
      else field.value = value;
    });
  }

  function bindSettings() {
    const form = $("#settings-form");
    if (!form) return;
    fillSettings(form, EV.settings);
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      const body = {};
      [...form.elements].filter((f) => f.name).forEach((f) => {
        body[f.name] = f.type === "checkbox" ? f.checked : ["number", "range"].includes(f.type) ? Number(f.value) : f.value;
      });
      try {
        EV.settings = await EV.api("/settings", { method: "PUT", body });
        EV.applyLanguage(EV.settings.language);
        EV.toast(EV.t("st.saved"));
      } catch (error) { EV.toast(error.message, "error"); }
    });
    $("#reset-sim").addEventListener("click", async () => {
      await EV.api("/simulation/reset", { method: "POST", body: { scenario: "normal" } });
      EV.toast(EV.t("st.resetdone"));
    });
    EV.on("language", (lang) => { form.elements.language.value = lang; });
  }

  EV.on("language", () => { renderAlerts(); renderHistory(); });
  EV.on("ready", () => {
    bindSettings();
    $("#clear-history")?.addEventListener("click", async () => {
      if (!window.confirm(EV.t("hi.confirm"))) return;
      await EV.api("/voice/history", { method: "DELETE" });
      renderHistory();
    });
    if ($("#alert-rows")) setInterval(renderAlerts, 5000);
  });
})();
