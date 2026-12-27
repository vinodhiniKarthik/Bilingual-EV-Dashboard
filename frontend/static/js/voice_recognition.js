/* Speech input with the browser's Web Speech API (Chrome and Edge). */
(() => {
  "use strict";
  const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  const { $ } = EV;
  let active = null;

  EV.canListen = Boolean(Recognition);

  /* One utterance. Resolves with the final transcript, rejects with an error code. */
  EV.listen = (lang, onPartial = () => {}) => new Promise((resolve, reject) => {
    if (!Recognition) { reject(new Error("unsupported")); return; }
    active?.abort();
    EV.stopSpeaking(); // do not transcribe our own reply
    const recognition = new Recognition();
    let settled = false;
    const finish = (fn, value) => { if (!settled) { settled = true; fn(value); } };
    recognition.lang = lang === "ta" ? "ta-IN" : "en-IN";
    recognition.interimResults = true;
    recognition.maxAlternatives = 1;
    recognition.onresult = (event) => {
      const result = event.results[event.results.length - 1];
      const text = result[0].transcript.trim();
      onPartial(text);
      if (result.isFinal && text) finish(resolve, text);
    };
    recognition.onerror = (event) => finish(reject, new Error(event.error));
    recognition.onend = () => { if (active === recognition) active = null; finish(reject, new Error("no-speech")); };
    active = recognition;
    recognition.start();
  });

  EV.on("ready", () => {
    const mic = $("#mic");
    if (!mic) return;
    const wave = $("#wave");
    const state = $("#voice-state");
    const show = (key) => { state.dataset.i18n = key; state.textContent = EV.t(key); };
    const busy = (on) => { mic.setAttribute("aria-pressed", String(on)); wave.classList.toggle("live", on); };
    if (!Recognition) {
      mic.disabled = true;
      show("voice.unsupported");
      return;
    }
    mic.addEventListener("click", async () => {
      if (active) { active.abort(); return; }
      busy(true);
      show("voice.listening");
      try {
        const text = await EV.listen(EV.lang, (partial) => { $("#command-input").value = partial; });
        busy(false);
        show("voice.processing");
        await EV.sendCommand(text, "speech");
        show("voice.tap");
      } catch (error) {
        busy(false);
        if (error.message === "aborted") { show("voice.tap"); return; }
        const known = ["not-allowed", "no-speech", "network"].includes(error.message) ? error.message : "generic";
        show(`voice.err.${known}`);
        EV.api("/voice/error", { method: "POST" }).catch(() => {});
      }
    });
  });
})();
