/* Speech output: the device's voice first, then an online Tamil voice if none is installed. */
(() => {
  "use strict";
  const synth = window.speechSynthesis;
  let player = null;
  let warned = false;
  const voiceFor = (lang) => synth?.getVoices().find((v) => v.lang.toLowerCase().startsWith(lang));
  synth?.getVoices(); // some browsers load the list lazily

  EV.stopSpeaking = () => { synth?.cancel(); player?.pause(); };

  async function online(commandId) {
    if (!EV.settings.online_tamil_voice || !commandId) return "none";
    player = new Audio(`/api/tts/${commandId}`);
    player.playbackRate = EV.settings.speech_rate || 1;
    try { await player.play(); return "online"; }
    catch { return "none"; }
  }

  /* Resolves to "browser", "online", "off" or "none" (nothing could speak). */
  EV.speak = async (text, lang, commandId) => {
    if (!EV.settings?.voice_enabled) return "off";
    EV.stopSpeaking();
    const voice = voiceFor(lang);
    if (lang === "ta" && !voice) {
      const result = await online(commandId);
      if (result === "none" && !warned) { EV.toast(EV.t("voice.notavoice"), "warning"); warned = true; }
      return result;
    }
    if (!synth) return "none";
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = lang === "ta" ? "ta-IN" : "en-IN";
    if (voice) utterance.voice = voice;
    utterance.rate = EV.settings.speech_rate || 1;
    synth.speak(utterance);
    return "browser";
  };
})();
