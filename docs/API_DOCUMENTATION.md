# API
Base URL `http://127.0.0.1:5000/api`. Requests and responses are JSON. POST, PUT and DELETE must send `Content-Type: application/json` (otherwise 415). Errors: `{"error": "message"}` with 400, 404, 405, 415 or 500.

| Method | Endpoint | Body / query | Returns |
|---|---|---|---|
| GET | /dashboard | `lang` | vehicle, battery, active alerts |
| GET | /vehicle/status | | vehicle state |
| GET | /battery/status | | battery estimate |
| GET | /battery/history | `limit` 1–2000 | telemetry items |
| POST | /voice/command | `text` (≤200), `language`, `source` | analysis and reply |
| POST | /voice/error | `{}` | records a recognition failure |
| GET | /voice/history | `limit` 1–500 | command items |
| DELETE | /voice/history | `{}` | deletes history |
| GET | /analytics | | battery and voice statistics |
| GET | /alerts | `lang`, `limit` | alert items |
| POST | /vehicle/headlights | `{"on": true}` | vehicle state |
| POST | /vehicle/mode | `{"mode": "eco"}` | vehicle state |
| POST | /simulation/start, /stop | `{}` | vehicle state |
| POST | /simulation/reset | `{"scenario": "low_battery"}` | vehicle state |
| GET | /tts/{command_id} | | MP3 of a stored Tamil reply (403, 404, 503) |
| GET / PUT | /settings | changed keys | settings |

## Example
```http
POST /api/voice/command
{"text": "Turn on the lights", "language": "en"}
```
```json
{"intent": "TURN_LIGHTS_ON", "language": "en", "confidence": 0.99,
 "concepts": ["lights", "on"], "status": "success",
 "response": "Headlights turned on.", "data": {"headlights_on": true}}
```
```http
GET /api/battery/status
```
```json
{"percentage": 77.9, "remaining_kwh": 23.37, "efficiency_km_per_kwh": 5.96,
 "estimated_range_km": 139.4, "temperature_c": 30.1, "capacity_kwh": 30.0,
 "is_estimate": true, "source": "simulation"}
```
(The command example is shortened.)
