from __future__ import annotations

from dataclasses import asdict, dataclass, field


@dataclass
class NLPResult:
    text: str
    normalized: str
    language: str
    intent: str
    confidence: float
    concepts: list[str] = field(default_factory=list)
    entities: dict = field(default_factory=dict)
    scores: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)
