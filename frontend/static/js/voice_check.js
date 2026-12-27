/* Guided microphone and speaker test. Results are recorded from what really happens. */
(() => {
  "use strict";
  const { $, el } = EV;
  const PHRASES = { en: "What is the battery level?", ta: "பேட்டரி நிலை என்ன?" };
  const results = {};

  const hear = (lang) => async () => {
    const text = await EV.listen(lang);
    const reply = await EV.api("/voice/command", { method: "POST", body: { text, language: lang, source: "speech" } });
    return { pass: reply.intent === "GET_BATTERY_STATUS" && reply.language === lang, detail: `"${text}" → ${reply.intent}` };
  };

  const say = (lang) => async () => {
    const reply = await EV.api("/voice/command", { method: "POST", body: { text: PHRASES[lang], language: lang } });
    const used = await EV.speak(reply.response, reply.language, reply.id);
    if (used === "none" || used === "off") return { pass: false, detail: EV.t(used === "off" ? "vc.off" : "vc.novoice") };
    return { ask: true, detail: `${EV.t("vc.engine")}: ${used}` };
  };

  async function permission() {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    stream.getTracks().forEach((track) => track.stop());
    return { pass: true, detail: EV.t("vc.granted") };
  }

  async function silence() {
    try {
      const text = await EV.listen("en");
      return { pass: false, detail: `"${text}"` };
    } catch (error) {
      return { pass: error.message === "no-speech", detail: error.message };
    }
  }

  const CHECKS = [
    { id: "permission", run: permission },
    { id: "hear_en", run: hear("en"), phrase: PHRASES.en },
    { id: "hear_ta", run: hear("ta"), phrase: PHRASES.ta },
    { id: "say_en", run: say("en") },
    { id: "say_ta", run: say("ta") },
    { id: "silence", run: silence },
  ];

  function mark(check, pass, detail) {
    results[check.id] = { pass, detail };
    render();
  }

  async function run(check) {
    results[check.id] = { detail: EV.t(check.phrase || check.id === "silence" ? "voice.listening" : "voice.processing") };
    render();
    try {
      const outcome = await check.run();
      if (outcome.ask) { results[check.id] = outcome; render(); }
      else mark(check, outcome.pass, outcome.detail);
    } catch (error) {
      mark(check, false, error.message || error.name);
    }
  }

  const label = (r) => EV.t(r?.pass === true ? "vc.pass" : r?.pass === false ? "vc.fail" : "vc.notrun");

  function render() {
    $("#checks").replaceChildren(...CHECKS.map((check) => {
      const r = results[check.id];
      const row = el("tr");
      const name = el("td", EV.t(`vc.${check.id}`));
      if (check.phrase) name.append(el("div", check.phrase, "phrase"));
      const action = el("td");
      const start = el("button", EV.t("vc.run"), "btn");
      start.id = `run-${check.id}`;
      start.addEventListener("click", () => run(check));
      action.append(start);
      const detail = el("td", r?.detail || "");
      if (r?.ask && r.pass === undefined) {
        const yes = el("button", EV.t("vc.heard"), "btn");
        const no = el("button", EV.t("vc.notheard"), "btn");
        yes.addEventListener("click", () => mark(check, true, r.detail));
        no.addEventListener("click", () => mark(check, false, r.detail));
        detail.append(el("br"), yes, " ", no);
      }
      const status = el("td");
      status.append(el("span", label(r), `tag ${r?.pass === true ? "success" : r?.pass === false ? "failed" : "warning"}`));
      row.append(name, action, detail, status);
      return row;
    }));
  }

  function download() {
    const lines = ["# Voice check report", "", `Date: ${new Date().toISOString()}`, `Browser: ${navigator.userAgent}`, "",
      "| Check | Result | Detail |", "|---|---|---|",
      ...CHECKS.map((c) => `| ${c.id} | ${label(results[c.id])} | ${(results[c.id]?.detail || "").replaceAll("|", "/")} |`)];
    const link = el("a");
    link.href = URL.createObjectURL(new Blob([lines.join("\n")], { type: "text/markdown" }));
    link.download = "voice_check_report.md";
    link.click();
    URL.revokeObjectURL(link.href);
  }

  EV.on("language", render);
  EV.on("ready", () => $("#download-report").addEventListener("click", download));
})();
