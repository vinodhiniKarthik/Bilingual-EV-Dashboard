PRAGMA journal_mode = WAL;

CREATE TABLE IF NOT EXISTS vehicle_state (
    id          INTEGER PRIMARY KEY CHECK (id = 1),
    state_json  TEXT    NOT NULL,
    updated_at  DATETIME NOT NULL
);

CREATE TABLE IF NOT EXISTS simulation_sessions (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    scenario    TEXT     NOT NULL,
    started_at  DATETIME NOT NULL,
    ended_at    DATETIME
);

CREATE TABLE IF NOT EXISTS battery_telemetry (
    id                 INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id         INTEGER NOT NULL REFERENCES simulation_sessions(id) ON DELETE CASCADE,
    sim_time_s         REAL    NOT NULL,
    battery_percentage REAL    NOT NULL CHECK (battery_percentage BETWEEN 0 AND 100),
    temperature        REAL    NOT NULL,
    estimated_range    REAL    NOT NULL,
    speed              REAL    NOT NULL,
    odometer_km        REAL    NOT NULL,
    recorded_at        DATETIME NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_telemetry_session ON battery_telemetry(session_id, sim_time_s);

CREATE TABLE IF NOT EXISTS voice_commands (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    recognized_text  TEXT NOT NULL,
    language         TEXT NOT NULL CHECK (language IN ('en','ta')),
    detected_intent  TEXT NOT NULL,
    confidence       REAL NOT NULL,
    execution_status TEXT NOT NULL,
    response         TEXT NOT NULL,
    latency_ms       REAL NOT NULL,
    source           TEXT NOT NULL DEFAULT 'typed',
    timestamp        DATETIME NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_commands_time ON voice_commands(timestamp);

CREATE TABLE IF NOT EXISTS alerts (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    code         TEXT NOT NULL,
    severity     TEXT NOT NULL,
    value        REAL,
    created_at   DATETIME NOT NULL,
    resolved_at  DATETIME
);
CREATE INDEX IF NOT EXISTS idx_alerts_open ON alerts(code, resolved_at);

CREATE TABLE IF NOT EXISTS user_settings (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
