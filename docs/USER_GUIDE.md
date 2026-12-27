# User guide
## Install and run
See the README. Settings can be changed in `.env` (port, simulation speed).

## Use
1. Choose **English** or **தமிழ்** at the top. This sets the recognition language.
2. Tap the microphone and speak, type a command, or tap an example.
3. The panel shows what was heard, the reply and how it was understood.
4. **Vehicle controls** loads scenarios such as low battery or high temperature.

## Tamil voice on Windows 11
Settings → Time & language → Speech → Manage voices → Add voices → Tamil, if offered. Edge may also provide online Tamil voices. Without one, the app tries an online Tamil voice, and shows text if that fails.

## Test your microphone
Open **Mic test** (`/voice-check`) in Chrome or Edge, run all six checks and download the report into `docs/`.

## Troubleshooting
| Problem | Fix |
|---|---|
| Microphone button greyed out | Use Chrome or Edge |
| Microphone blocked | Allow it in site settings; use `127.0.0.1` or `localhost` |
| "Speech service could not be reached" | Recognition needs internet |
| Port in use | Set `EV_PORT=5001` in `.env` |

## Five-minute demo
Dashboard → ask battery in English → switch to தமிழ் and ask again → "விளக்குகளை இயக்கு" (watch the beams) → load *Low battery* and show the alert → Analytics → Command history.

## Publish to GitHub
```powershell
git init
git add .
git commit -m "YourMozhi: bilingual voice dashboard"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo>.git
git push -u origin main
```
