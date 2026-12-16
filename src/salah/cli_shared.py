"""Shared labels and formatting helpers (no CLI dependencies)."""

LABELS = {
    "fajr": "Fajr",
    "sunrise": "Sunrise",
    "dhuhr": "Dhuhr",
    "asr": "Asr",
    "maghrib": "Maghrib",
    "isha": "Isha",
}


def fmt_time(dt, fmt: str) -> str:
    if fmt == "12h":
        return dt.strftime("%-I:%M %p")
    return dt.strftime("%H:%M")
