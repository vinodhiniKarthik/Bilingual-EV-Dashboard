"""Exercise the voice code paths in a real browser with FAKE speech engines.

This checks the app's handling of results and errors. It does not measure
recognition accuracy or audio output: use the Mic test page for that.
"""
from __future__ import annotations

import sys
import tempfile
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright
from werkzeug.serving import make_server

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import create_app  # noqa: E402
from backend.services import speech_service  # noqa: E402

PORT = 5079
FAKE = """
window.__spoken = []; window.__played = []; window.__next = {text: ''}; window.__voices = [{lang: 'en-IN'}];
window.webkitSpeechRecognition = window.SpeechRecognition = class {
  start() { setTimeout(() => {
    const n = window.__next;
    if (n.error) this.onerror({error: n.error});
    else this.onresult({results: [Object.assign([{transcript: n.text}], {isFinal: true})]});
    this.onend();
  }, 50); }
  abort() {}
};
Object.defineProperty(window, 'speechSynthesis', {value: {getVoices: () => window.__voices, cancel() {},
  speak: (u) => window.__spoken.push(u.lang)}});
window.SpeechSynthesisUtterance = class { constructor(t) { this.text = t; } set voice(v) {} };
window.Audio = class { constructor(src) { this.src = src; } play() { window.__played.push(this.src); return Promise.resolve(); } pause() {} };
"""


def main() -> int:
    speech_service.tamil_mp3 = lambda text: b"ID3"
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        app = create_app({"DB_PATH": str(Path(tmp) / "v.db")})
        server = make_server("127.0.0.1", PORT, app, threaded=True)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            errors: list[str] = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.add_init_script(FAKE)
            page.goto(f"http://127.0.0.1:{PORT}/dashboard")
            page.wait_for_timeout(600)

            def check(name: str, ok: bool) -> None:
                nonlocal failures
                failures += not ok
                print("PASS" if ok else "FAIL", name)

            def mic(**result) -> None:
                page.evaluate("r => { window.__next = r; }", result)
                page.click("#mic")
                page.wait_for_timeout(700)

            def lang(code: str) -> None:
                page.click(".lang summary")
                page.click(f"[data-lang={code}]")
                page.wait_for_timeout(400)

            mic(text="What is the battery level?")
            check("English result gives a reply", "percent" in page.inner_text("#reply"))
            check("English reply uses browser voice", page.evaluate("__spoken.at(-1)") == "en-IN")
            for code, fragment in (("not-allowed", "blocked"), ("no-speech", "No speech"), ("network", "speech service")):
                mic(error=code)
                check(f"error message for {code}", fragment in page.inner_text("#voice-state"))
            lang("ta")
            mic(text="பேட்டரி நிலை என்ன?")
            check("Tamil result gives a Tamil reply", "சதவீதம்" in page.inner_text("#reply"))
            check("no Tamil voice: online fallback used", "/api/tts/" in (page.evaluate("__played.at(-1)") or ""))
            page.evaluate("__voices.push({lang: 'ta-IN'})")
            mic(text="பேட்டரி நிலை என்ன?")
            check("installed Tamil voice preferred", page.evaluate("__spoken.at(-1)") == "ta-IN")
            lang("en")
            page.goto(f"http://127.0.0.1:{PORT}/voice-check")
            page.wait_for_timeout(600)
            page.evaluate("__next = {text: 'What is the battery level?'}")
            page.click("#run-hear_en")
            page.wait_for_timeout(700)
            check("Mic test records a pass", "Pass" in page.inner_text("#checks tr:nth-child(2)"))
            page.evaluate("__next = {text: 'play music'}")
            page.click("#run-hear_en")
            page.wait_for_timeout(700)
            check("Mic test records a fail", "Fail" in page.inner_text("#checks tr:nth-child(2)"))
            with page.expect_download() as info:
                page.click("#download-report")
            check("report downloads", info.value.suggested_filename == "voice_check_report.md")
            check("no script errors", not errors)
            browser.close()
        server.shutdown()
    return failures


if __name__ == "__main__":
    import logging
    logging.getLogger("werkzeug").disabled = True
    sys.exit(main())
