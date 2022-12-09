"""Dump Pocket Archive entries into a digest for notes."""
from __future__ import annotations

from src.catalog import load_catalog


def summarize_recent(limit: int = 3) -> list[str]:
    catalog = load_catalog()
    return [f"{entry['timestamp']}: {entry['text']}" for entry in catalog[-limit:]]


def main() -> None:
    print("Recent seeds")
    for line in summarize_recent():
        print("-", line)


if __name__ == "__main__":
    main()
