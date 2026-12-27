 <div align="center">

# 🚗 YourMozhi

### Bilingual EV Voice Dashboard

**Talk to your electric vehicle dashboard in Tamil or English**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Backend-000000?logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-Frontend-F7DF1E?logo=javascript&logoColor=black)
![Chart.js](https://img.shields.io/badge/Chart.js-Analytics-FF6384?logo=chartdotjs&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-117%20passed-brightgreen)

[Features](#key-features) • [Screenshots](#screenshots) • [Quick Start](#quick-start) • [Commands](#sample-commands) • [Architecture](#system-architecture) • [Documentation](#documentation)

</div>

---

## Overview

**YourMozhi** (*mozhi* means "language" in Tamil) is a software prototype that lets users interact with a simulated electric vehicle dashboard using Tamil and English voice or text commands.

It explores accessible in-vehicle interaction through a bilingual interface and a rule-based Natural Language Processing (NLP) pipeline.

> [!IMPORTANT]
> This project uses **simulated vehicle data**. It is not connected to a physical electric vehicle, battery management system (BMS), OBD-II device or real sensors.

## Key Features

| Area | What you get |
|---|---|
| 🎙️ **Voice & text** | Tamil and English commands, with spoken and on-screen responses |
| 🧠 **NLP** | Language detection, entity extraction and rule-based intent classification |
| 🔋 **Vehicle status** | Battery percentage, estimated range, speed and temperature |
| 🎛️ **Virtual controls** | Headlights and Eco, Normal and Sport driving modes |
| 📊 **Analytics** | Battery analytics, visual charts and simulated telemetry |
| 🔔 **Monitoring** | Configurable alerts, command history and driving scenarios |
| ⚙️ **Engineering** | REST API, SQLite integration, automated tests and GitHub Actions |

## Screenshots

### Dashboard

![Dashboard](docs/screenshots/02_dashboard.png)

### Bilingual Interface

<table>
  <tr>
    <th width="50%">English</th>
    <th width="50%">தமிழ்</th>
  </tr>
  <tr>
    <td><img src="docs/screenshots/02_dashboard_english.png" alt="English dashboard"></td>
    <td><img src="docs/screenshots/03_dashboard_tamil.png" alt="Tamil dashboard"></td>
  </tr>
</table>

<details>
<summary><b>More screenshots: Analytics, Alerts and Mobile View</b></summary>

#### Analytics

![Analytics](docs/screenshots/04_analytics.png)

#### Alerts

![Alerts](docs/screenshots/07_alerts.png)

#### Mobile View

<img src="docs/screenshots/09_mobile.png" alt="Mobile view" width="320">

</details>

## Quick Start

### Prerequisites

- Python 3.10 or later
- Google Chrome or Microsoft Edge
- Git

### Setup

**1. Clone the repository**

```bash
git clone https://github.com/vinodhiniKarthik/Bilingual-EV-Dashboard.git
cd Bilingual-EV-Dashboard
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the environment**

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Run the application**

```bash
python app.py
```

**6. Open the dashboard**

Visit [http://127.0.0.1:5000](http://127.0.0.1:5000) and allow microphone access to use voice commands.

## Sample Commands

| Action | English | தமிழ் |
|---|---|---|
| Battery level | "What is my battery percentage?" | "பேட்டரி நிலை என்ன?" |
| Driving range | "How far can I go?" | "பயண தூரம் என்ன?" |
| Headlights | "Turn on the lights" | "விளக்குகளை இயக்கு" |
| Speed | "Show vehicle speed" | "வாகனத்தின் வேகத்தைக் காட்டு" |
| Eco mode | "Switch to eco mode" | "ஈக்கோ பயன்முறைக்கு மாற்று" |

## System Architecture

![System Architecture](docs/images/architecture.svg)

The application follows a modular pipeline:

```mermaid
flowchart LR
    A[Voice or Text Input] --> B[Speech Processing and Language Detection]
    B --> C[Entity Extraction and Intent Classification]
    C --> D[Command Processing]
    D --> E[Service and Database Operations]
    E --> F[Response Generation and Localization]
    F --> G[Dashboard Display and Speech Output]
```

## Technology Stack

| Layer | Technologies |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Voice input | Browser Web Speech API |
| NLP | Rule-based language detection, entity extraction and intent classification |
| Charts | Chart.js |
| Localization | JSON (Tamil and English) |
| Testing | Pytest |
| Version control | Git and GitHub |

## Project Structure

```text
Bilingual-EV-Dashboard/
├── .github/
│   └── workflows/        # GitHub Actions
├── backend/
│   ├── api/
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── services/
│   └── utils/
├── database/
├── docs/
│   ├── images/
│   └── screenshots/
├── frontend/
│   ├── static/
│   └── templates/
├── localization/         # Tamil and English strings
├── scripts/
├── simulation/           # Simulated vehicle data
├── tests/
├── app.py
├── config.py
├── requirements.txt
├── run.bat
└── verify.bat
```

## Testing

Run the complete verification suite on Windows:

```powershell
.\verify.bat
```

Or run Pytest directly:

```bash
pytest
```

The current verified version has passed **117 automated tests**.

> [!NOTE]
> The NLP evaluation datasets are limited test collections. Their results should not be interpreted as universal language-recognition accuracy.

## Documentation

| Planning | Design | Usage & Quality |
|---|---|---|
| [Project Overview](docs/PROJECT_OVERVIEW.md) | [System Architecture](docs/SYSTEM_ARCHITECTURE.md) | [User Guide](docs/USER_GUIDE.md) |
| [Problem Statement](docs/PROBLEM_STATEMENT.md) | [Module Design](docs/MODULE_DESIGN.md) | [Test Report](docs/TEST_REPORT.md) |
| [Requirements](docs/REQUIREMENTS.md) | [Database Design](docs/DATABASE_DESIGN.md) | [Limitations](docs/LIMITATIONS.md) |
| [SDLC](docs/SDLC.md) | [API Documentation](docs/API_DOCUMENTATION.md) | [Future Enhancements](docs/FUTURE_ENHANCEMENTS.md) |

## Limitations

- Vehicle telemetry is simulated, and no actual vehicle control is performed.
- Speech recognition depends on browser capabilities and microphone quality.
- Tamil and Tanglish recognition may vary with speech transcription.
- Intent classification uses predefined rules and lexical patterns, not a trained machine-learning model.

## Roadmap

- [ ] Integration with real EV telemetry hardware
- [ ] Improved Tamil and Tanglish speech recognition
- [ ] More flexible NLP and multilingual command handling
- [ ] Real-time vehicle data integration
- [ ] Expanded analytics and predictive monitoring

## Third-Party Components

- **Chart.js:** MIT License
- **Lato** and **Noto Sans Tamil** fonts: SIL Open Font License 1.1

License files are included alongside the respective font assets.

---

<div align="center">

**YourMozhi: Making EV dashboard interaction more accessible through Tamil and English voice technology.**

⭐ If you find this project useful, consider giving it a star!

</div>