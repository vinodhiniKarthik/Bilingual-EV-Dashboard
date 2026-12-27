"""Console logger with a consistent format."""
from __future__ import annotations

import logging

_FORMAT = "%(asctime)s %(levelname)-7s %(name)s: %(message)s"


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(f"ev.{name}")
    if not logging.getLogger("ev").handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter(_FORMAT))
        root = logging.getLogger("ev")
        root.addHandler(handler)
        root.setLevel(logging.INFO)
    return logger
