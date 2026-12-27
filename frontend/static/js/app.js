/* Core: shared namespace, API client, translation, language switch, event bus. */
(() => {
  "use strict";
  const bundles = JSON.parse(document.getElementById("i18n").textContent);
  const bus = new EventTarget();
  const EV = (window.EV = {
    lang: "en",
    settings: null,
    t: (key) => bundles[EV.lang][key] ?? bundles.en[key] ?? key,
    on: (name, fn) => bus.addEventListener(name, (e) => fn(e.detail)),
    emit: (name, detail) => bus.dispatchEvent(new CustomEvent(name, { detail })),
    $: (selector) => document.querySelector(selector),
    async api(path, { method = "GET", body } = {}) {
      const options = { method, headers: {} };
      if (method !== "GET") {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body ?? {});
      }
      const response = await fetch(`/api${path}`, options);
      const data = await response.json().catch(() => ({}));
      if (!response.ok) throw new Error(data.error || `HTTP ${response.status}`);
      return data;
    },
    el(tag, text, className) {
      const node = document.createElement(tag);
      if (text !== undefined) node.textContent = text; // never innerHTML: transcripts are untrusted
      if (className) node.className = className;
      return node;
    },
    time: (iso) => new Date(iso).toLocaleTimeString(EV.lang === "ta" ? "ta-IN" : "en-IN"),
  });

  EV.applyLanguage = (lang) => {
    EV.lang = lang === "ta" ? "ta" : "en";
    document.documentElement.lang = EV.lang;
    document.querySelectorAll("[data-i18n]").forEach((n) => { n.textContent = EV.t(n.dataset.i18n); });
    document.querySelectorAll("[data-i18n-placeholder]").forEach((n) => { n.placeholder = EV.t(n.dataset.i18nPlaceholder); });
    document.querySelectorAll("[data-i18n-label]").forEach((n) => n.setAttribute("aria-label", EV.t(n.dataset.i18nLabel)));
    document.querySelectorAll("[data-lang]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lang === EV.lang)));
    EV.emit("language", EV.lang);
  };

  // Runs after every deferred script has subscribed to events.
  document.addEventListener("DOMContentLoaded", async () => {
    document.querySelectorAll("[data-lang]").forEach((button) => button.addEventListener("click", async () => {
      button.closest("details")?.removeAttribute("open");
      EV.applyLanguage(button.dataset.lang);
      try { EV.settings = await EV.api("/settings", { method: "PUT", body: { language: EV.lang } }); }
      catch (error) { EV.toast?.(error.message, "error"); }
    }));
    EV.$("#help-close")?.addEventListener("click", () => { EV.$("#help-box").hidden = true; });
    try { EV.settings = await EV.api("/settings"); }
    catch { EV.settings = { language: "en", voice_enabled: true, speech_rate: 1, speed_unit: "kmh" }; }
    EV.applyLanguage(EV.settings.language);
    EV.emit("ready", EV.settings);
  });
})();
