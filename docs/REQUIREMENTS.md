# Requirements

## Functional
| ID | Requirement | Verified by |
|---|---|---|
| F1 | Accept Tamil and English commands by voice or text | test_voice.py; microphone: manual |
| F2 | Identify intent and execute only approved operations | test_nlp.py, test_voice.py |
| F3 | Show battery, range, speed, temperature, status | test_api.py, screenshots |
| F4 | Control virtual headlights and drive mode | test_vehicle.py |
| F5 | Simulate scenarios reproducibly | test_simulation.py |
| F6 | Raise configurable alerts | test_alerts.py |
| F7 | Reply in the language spoken | test_voice.py |
| F8 | Store command and telemetry history | test_voice.py, test_simulation.py |
| F9 | Provide battery analytics | test_api.py, screenshots |
| F10 | Persist user settings | test_api.py |

## Non-functional
- Input validation, parameterised SQL, CSP headers, JSON-only writes
- Works offline except for the browser's speech recognition service
- Responsive from 390 px to desktop; keyboard focus visible; reduced motion respected

## Environment
Windows 11, Python 3.13, VS Code, Chrome or Edge.
