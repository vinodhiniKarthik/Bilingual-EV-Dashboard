# Database design
SQLite, created automatically at `database/ev_dashboard.db` from `backend/database/schema.sql`.

![ER diagram](images/er_diagram.svg)

- One foreign key: `battery_telemetry.session_id → simulation_sessions.id`
- Indexes on telemetry (session, time), command time and open alerts
- `CHECK` constraints on language and battery percentage
- All SQL is parameterised and lives in `repositories/`, `db.py` and `simulation_service.py` (vehicle state)
- Runs of 6+ digits in commands are masked before storage
