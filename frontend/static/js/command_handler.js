/* Sends a command to the backend and renders the reply and pipeline trace. */
(() => {
  "use strict";
  const { $, el } = EV;
  const EXAMPLES = {
    en: ["What is my battery percentage?", "How far can I go?", "Show vehicle speed", "Turn on the lights", "Switch to eco mode", "What is the vehicle status?", "Show alerts"],
    ta: ["பேட்டரி நிலை என்ன?", "பயண தூரம் என்ன?", "வாகனத்தின் வேகத்தைக் காட்டு", "விளக்குகளை இயக்கு", "விளக்குகளை அணை", "ஈக்கோ பயன்முறைக்கு மாற்று", "வாகனத்தின் நிலை என்ன?"],
  };

  EV.sendCommand = async (text, source = "typed") => {
    try {
      const r = await EV.api("/voice/command", { method: "POST", body: { text, language: EV.lang, source } });
      $("#exchange").hidden = false;
      $("#heard").textContent = r.text;
      $("#reply").textContent = r.response;
      $("#t-lang").textContent = r.language === "ta" ? "தமிழ்" : "English";
      $("#t-concepts").textContent = r.concepts.join(", ") || "none";
      $("#t-intent").textContent = r.intent;
      $("#t-meter").value = r.confidence;
      $("#t-confidence").textContent = r.confidence.toFixed(2);
      $("#t-status").textContent = r.status;
      $("#t-latency").textContent = `${r.latency_ms} ms`;
      $("#command-input").value = "";
      EV.speak(r.response, r.language, r.id);
      EV.emit("command", r);
    } catch (error) {
      EV.toast(error.message || EV.t("voice.err.server"), "error");
    }
  };

  function renderExamples() {
    const list = $("#examples");
    if (!list) return;
    list.replaceChildren(...EXAMPLES[EV.lang].map((text) => {
      const item = el("li");
      const button = el("button", text);
      button.type = "button";
      button.addEventListener("click", () => EV.sendCommand(text));
      item.append(button);
      return item;
    }));
  }

  EV.on("language", renderExamples);
  EV.on("ready", () => {
    $("#command-form")?.addEventListener("submit", (event) => {
      event.preventDefault();
      const text = $("#command-input").value.trim();
      if (text) EV.sendCommand(text);
    });
  });
})();
