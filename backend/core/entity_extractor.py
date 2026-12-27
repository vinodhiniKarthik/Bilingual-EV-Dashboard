
"""Maps English, Tamil, colloquial Tamil and Tanglish to language-independent concepts.

English phrases match exactly. Tamil and Tanglish entries use token-prefix
matching to support common spoken and spelling variations.
"""
from __future__ import annotations


LEXICON: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    # concept: (English words/phrases, Tamil and Tanglish stems)

    "battery": (
        ("battery", "batteries", "charge", "soc", "charge level",
         "battery level", "battery percentage"),
        ("பேட்டரி", "பாட்டரி", "மின்கல", "சார்ஜ்",
         "batt", "battery", "charge", "saarj"),
    ),

    "percent": (
        ("percentage", "percent", "level", "evlo", "evalo",
         "evvalavu", "how much", "how many"),
        ("சதவீத", "அளவு", "எவ்வளவு"),
    ),

    "range": (
        ("range", "distance", "how far", "mileage", "kilometers",
         "kilometres", "remaining distance"),
        ("தூர", "ரேஞ்ச்", "கிலோமீட்டர்",
         "dhooram", "thooram", "dooram", "range"),
    ),

    "speed": (
        ("speed", "how fast", "how quickly", "velocity", "speedometer"),
        ("வேக", "ஸ்பீட்", "vegam", "vega", "vegam"),
    ),

    "temperature": (
        ("temperature", "temp", "how hot", "hot", "thermal",
         "heat", "overheating"),
        ("வெப்ப", "சூடு", "சூடா", "டெம்பரேச்சர்",
         "veppam", "soodu", "temperature"),
    ),

    "lights": (
        ("light", "lights", "headlight", "headlights", "head lights",
         "headlamp", "headlamps", "lamp", "lamps", "illumination"),
        ("விளக்", "லைட்", "ஹெட்லைட்", "வெளிச்ச",
         "velicham", "vilakku", "light", "lights"),
    ),

    "on": (
        ("on", "enable", "activate", "start", "turn on",
         "switch on", "podu", "poda", "podunga", "venum",
         "venum", "vendum"),
        ("இயக்", "ஆன்", "ஆண்", "போடு", "போட", "எரியவிடு",
         "ஒளிர", "வேண்டும்", "வேணும்"),
    ),

    "off": (
        ("off", "disable", "deactivate", "stop", "kill", "shut",
         "turn off", "switch off", "anaichidu", "anaichu",
         "anaichidu", "anaichidu", "niruthu"),
        ("அணை", "ஆஃப்", "ஆப்", "நிறுத்",
         "அணைச்சு", "அணைச்சிடு", "அணைத்துவிடு"),
    ),

    "vehicle": (
        ("vehicle", "car", "ev", "electric vehicle", "automobile"),
        ("வாகன", "வண்டி", "கார்", "vandi", "kaar", "car"),
    ),

    "status": (
        ("status", "condition", "summary", "report", "overview"),
        ("நிலை", "நிலவர", "nilai", "nilamai"),
    ),

    "howis": (
        ("how is", "hows", "epdi", "eppadi", "epadi"),
        ("எப்படி",),
    ),

    "analytics": (
        ("analytics", "analysis", "history", "consumption",
         "usage", "statistics", "chart", "graph", "trend"),
        ("பகுப்பாய்", "வரலாற", "நுகர்வ", "பயன்பாட",
         "வரைபட", "புள்ளிவிவர"),
    ),

    "eco": (
        ("eco", "economy", "economical", "energy saving"),
        ("ஈக்கோ", "எக்கோ", "சிக்கன", "sikkanam", "eco"),
    ),

    "normal": (
        ("normal", "comfort", "standard"),
        ("சாதாரண", "நார்மல்", "normal"),
    ),

    "sport": (
        ("sport", "sports", "performance"),
        ("ஸ்போர்ட்", "விளையாட்ட", "sport"),
    ),

    "mode": (
        ("mode", "drive mode", "driving mode"),
        ("பயன்முறை", "முறை", "மோட்", "murai", "mode"),
    ),

    "alerts": (
        ("alert", "alerts", "warning", "warnings",
         "notification", "notifications"),
        ("எச்சரிக்கை", "அறிவிப்ப"),
    ),

    "help": (
        ("help", "what can you do", "commands", "what can i say"),
        ("உதவி", "கட்டளை", "என்ன செய்ய முடியும்", "udhavi"),
    ),

    "negation": (
        ("dont", "do not", "not", "never", "no", "without",
         "venam", "vendam", "vendaam", "venave venam"),
        ("வேண்டாம்", "வேண்டா", "கூடாது"),
    ),
}


# Prevent common words from accidentally matching unrelated Tamil stems.
_EXCLUSIONS = {
    "on": ("ஆன்லைன்",),
    "vehicle": ("கார்ட்",),
}


def concepts(normalized: str) -> list[str]:
    """Extract language-independent concepts from normalized text."""

    tokens = normalized.split()
    padded = f" {normalized} "
    found: list[str] = []

    for name, (english, tamil) in LEXICON.items():

        # Match complete English words and phrases.
        hit = any(f" {term} " in padded for term in english)

        # Match Tamil and Tanglish stems.
        if not hit:
            for stem in tamil:

                if " " in stem:
                    hit = stem in normalized

                else:
                    hit = any(
                        token.startswith(stem)
                        and not token.startswith(
                            _EXCLUSIONS.get(name, ("\0",))
                        )
                        for token in tokens
                    )

                if hit:
                    break

        if hit:
            found.append(name)

    # Infer indirect requests to turn on lights.
    request_words = {
        "need", "needs", "needed",
        "want", "wants", "require", "requires",
        "venum", "venum", "vendum",
    }

    if (
        "lights" in found
        and "on" not in found
        and "off" not in found
        and "negation" not in found
        and (
            any(word in request_words for word in tokens)
            or "தேவை" in normalized
            or "வேண்டும்" in normalized
            or "வேணும்" in normalized
        )
    ):
        found.append("on")

    return found


def entities(found: list[str]) -> dict:
    """Build entities from extracted concepts."""

    result = {}

    for part in (
        "battery",
        "lights",
        "speed",
        "temperature",
        "range",
        "vehicle",
    ):
        if part in found:
            result["subject"] = part
            break

    if "lights" in found and ({"on", "off"} & set(found)):
        result["state"] = "off" if "off" in found else "on"

    for mode in ("eco", "normal", "sport"):
        if mode in found:
            result["drive_mode"] = mode

    return result

