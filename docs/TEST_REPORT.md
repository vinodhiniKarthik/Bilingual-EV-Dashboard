# Test report
Environment used: Linux, Python 3.13.18, headless Chromium, 27 December 2026. **Not yet run on Windows 11.**

## Automated tests
`pytest`: **117 passed, 0 failed**, also from a fresh virtual environment (versions in `requirements-tested.txt`).

## Intent classification (typed text, not audio)
| Set | Size | Result |
|---|---|---|
| Development phrases (rules written for these) | 50 | 50/50 (100%) |
| Held-out phrases, **first blind run** | 40 | **30/40 (75%)**: English 15/23, Tamil 15/17 |
| Same set after adding vocabulary for the misses | 40 | 38/40 (95%), *no longer a blind test* |

Report **75%** as the estimate for unseen phrasing. Both sets are small and written by the same author as the rules, so real users will probably do worse. Remaining misses: "I need some light", "வெளிச்சம் தேவை".

## Voice code paths with fake speech engines
`python scripts/check_voice_flows.py`: 12/12 passed (results, permission and recognition errors, voice selection, Tamil fallback, Mic test page). This says nothing about recognition accuracy or real audio. The online Tamil voice was faked: the real service was not reachable from the test environment.

## Server time (in-process test client, 200 requests)
| Endpoint | Median | 95th percentile |
|---|---|---|
| GET /api/dashboard | 1.5 ms | 1.6 ms |
| POST /api/voice/command | 1.7 ms | 1.8 ms |

Excludes network, browser and speech recognition time.

## Browser check
All pages in English and Tamil at 390 px: no horizontal scrolling. Desktop walkthrough: no console errors.

## Microphone tests (to be done by you on the Mic test page; not tested here)
| Check | Result |
|---|---|
| Microphone permission | Not run |
| English recognition | Not run |
| Tamil recognition | Not run |
| Spoken English reply | Not run |
| Spoken Tamil reply | Not run |
| Recognition failure (silence) | Not run |

Also try blocking the microphone in the browser: the app should explain how to allow it.
Repeat with several speakers to compare Tamil and English recognition.
