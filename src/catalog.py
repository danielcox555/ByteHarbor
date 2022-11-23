"""Utility to keep Pocket Archive seeds organized."""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Iterable


def catalog_path() -> Path:
    return Path("data") / "catalog.json"


def ensure_catalog() -> None:
    path = catalog_path()
    path.parent.mkdir(exist_ok=True)
    if not path.exists():
        path.write_text("[]")


def load_catalog() -> list[dict]:
    ensure_catalog()
    with open(catalog_path(), "r", encoding="utf-8") as fh:
        content = json.load(fh)
    return content


def record_seed(text: str, tags: Iterable[str] | None = None) -> None:
    ensure_catalog()
    entry = {
        "text": text,
        "tags": sorted(tags or []),
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }
    catalog = load_catalog()
    catalog.append(entry)
    with open(catalog_path(), "w", encoding="utf-8") as fh:
        json.dump(catalog, fh, indent=2)
