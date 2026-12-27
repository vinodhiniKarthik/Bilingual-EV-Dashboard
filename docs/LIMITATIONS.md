# Limitations
- **No trained AI/ML model.** NLP is rule-based.
- **No physical integration:** no battery, BMS, OBD-II or vehicle sensors. It cannot control a real vehicle.
- **No real vehicle data.** Physics and constants are simplified and illustrative.
- **Recognition is the browser's.** Chrome and Edge normally send audio to an online service, so it needs internet and audio leaves the computer. Firefox lacks support. Tamil accuracy has not been measured here.
- **Rule-based NLP.** Unseen phrasing can fail (75% on the first blind set). No context or follow-up commands, no Tanglish in Latin script.
- **Tamil voice output** uses an installed voice, otherwise an online service (gTTS, an unofficial client of Google's speech service). That needs internet, may stop working, and receives the reply text. It can be turned off in Settings.
- **Voice replies and analytics use km/h** even when the dashboard shows mph.
- **Single user, single process**, local use only: no login. Do not expose it to the internet.
- The built-in `python app.py` server is for development.
