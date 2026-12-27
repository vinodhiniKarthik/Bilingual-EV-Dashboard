# System architecture
![Architecture](images/architecture.svg)

Layers only call downwards: **API → core/services → repositories → SQLite**. The `simulation` package is pure computation with no Flask or database code. `backend/container.py` wires objects together once, at start-up.

## One voice command
![Pipeline](images/nlp_pipeline.svg)

## Simulation timing
There is no background thread. Each request first simulates the time elapsed since the last one (multiplied by `EV_TIME_SCALE`, at most one hour per request) in fixed 5 s steps. A sample is stored every 30 simulated seconds. A lock serialises state changes. Run a single server process.
