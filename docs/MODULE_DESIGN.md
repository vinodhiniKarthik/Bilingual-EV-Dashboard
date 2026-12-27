# Module design
| Module | Files | Responsibility |
|---|---|---|
| Speech input | js/voice_recognition.js | Web Speech API, microphone states, errors |
| Text cleaning | core/speech_processor.py | Unicode NFC, punctuation, question detection |
| Language detection | core/language_detector.py | Tamil script ratio |
| Entities | core/entity_extractor.py | English words and Tamil stems → concepts |
| Intent | core/intent_classifier.py | Weighted rules; ties and negated actions are rejected |
| Replies | core/response_generator.py, localization/ | Tamil and English sentences |
| Pipeline | core/voice_engine.py | Analyse, execute, reply, record |
| Allow-list | services/command_service.py | Only functions a command can reach |
| Vehicle, battery | services/*, simulation/* | State, controls, energy, range, temperature |
| Alerts | services/alert_service.py | Raise once on entry, resolve on exit |
| Analytics | services/analytics_service.py | Pandas summaries, NumPy trend for time to empty |
| Speech output | js/voice_response.js | Speech Synthesis API |

## Battery model (illustrative constants, not a real vehicle)
- Capacity 30 kWh; efficiency eco 7.0, normal 6.0, sport 4.8 km/kWh
- Above 50 km/h efficiency is divided by `1 + ((v − 50)/90)²`
- Loads: electronics 0.4 kW, headlights 0.12 kW
- Range = remaining kWh × efficiency
- Temperature moves exponentially (420 s constant) toward `30 + 0.55·kW` (+22 °C in the overheating scenario)

## Tamil matching
Tamil attaches suffixes to words, so the lexicon stores stems (`வேக` matches `வேகம்`, `வேகத்தை`). This is simple and explainable but not full morphological analysis.
