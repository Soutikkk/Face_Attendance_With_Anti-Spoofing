"""Local CSV attendance storage."""

import csv
from datetime import datetime, timezone
from pathlib import Path

FIELDS = ("name", "timestamp_utc")


def record_attendance(name: str, path: Path = Path("data/attendance.csv")) -> None:
    """Append one attendance event, creating its parent directory and header."""
    clean_name = " ".join(name.split())
    if not clean_name:
        raise ValueError("name must not be empty")
    path.parent.mkdir(parents=True, exist_ok=True)
    needs_header = not path.exists() or path.stat().st_size == 0
    with path.open("a", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=FIELDS)
        if needs_header:
            writer.writeheader()
        writer.writerow({"name": clean_name, "timestamp_utc": datetime.now(timezone.utc).isoformat()})
