"""Start the app on a temporary database and capture real screenshots.

Needs: pip install playwright && playwright install chromium
"""
from __future__ import annotations

import sys
import tempfile
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright
from werkzeug.serving import make_server

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app import create_app  # noqa: E402

OUT = ROOT / "docs" / "screenshots"
PORT = 5077


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        app = create_app({"DB_PATH": str(Path(tmp) / "shots.db"), "TIME_SCALE": 1})
        sim = app.extensions["ev"].simulation
        settings = app.extensions["ev"].settings
        settings.update({"voice_enabled": False})  # headless browser has no speakers
        sim.advance(1500)  # 25 simulated minutes of history
        server = make_server("127.0.0.1", PORT, app, threaded=True)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        errors: list[str] = []
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1440, "height": 950})
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: m.type == "error" and errors.append(m.text))

            def open_page(path: str) -> None:
                page.goto(f"http://127.0.0.1:{PORT}{path}")
                page.wait_for_timeout(900)

            def shot(name: str) -> None:
                page.screenshot(path=str(OUT / f"{name}.png"))

            def say(text: str) -> None:
                page.fill("#command-input", text)
                page.press("#command-input", "Enter")
                page.wait_for_timeout(700)

            open_page("/")
            shot("01_home")
            open_page("/dashboard")
            shot("02_dashboard")
            say("Turn on the lights")
            say("What is my battery percentage?")
            page.wait_for_timeout(2600)
            shot("02_dashboard_english")
            page.click(".lang summary"); page.click("[data-lang=ta]")
            page.wait_for_timeout(500)
            say("பேட்டரி நிலை என்ன?")
            page.wait_for_timeout(2600)
            shot("03_dashboard_tamil")
            for text in ("வேகம் என்ன?", "விளக்குகளை அணை", "Open the window", "How far can I go?"):
                say(text)
            page.click(".lang summary"); page.click("[data-lang=en]")
            page.wait_for_timeout(500)
            open_page("/analytics")
            page.screenshot(path=str(OUT / "04_analytics.png"), full_page=True)
            open_page("/history")
            shot("05_command_history")
            open_page("/controls")
            page.select_option("#scenario", "low_battery")
            page.click("#load-scenario")
            sim.advance(300)
            page.wait_for_timeout(2600)
            shot("06_controls_low_battery")
            open_page("/alerts")
            shot("07_alerts")
            settings.update({"voice_enabled": True})
            open_page("/settings")
            shot("08_settings")
            page.set_viewport_size({"width": 390, "height": 844})
            open_page("/dashboard")
            page.wait_for_timeout(1500)
            shot("09_mobile")
            overflow = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            browser.close()
        server.shutdown()
    print("mobile horizontal overflow px:", overflow)
    print("browser errors:", errors or "none")


if __name__ == "__main__":
    main()
