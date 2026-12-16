"""Live countdown mode (`salah --watch`)."""

from __future__ import annotations

import shutil
import subprocess
import sys
from datetime import datetime, timedelta

from .cli_shared import LABELS, fmt_time

PRAYER_SEQUENCE = ("fajr", "dhuhr", "asr", "maghrib", "isha")

CLEAR_LINE = "\r\x1b[2K"


def countdown(seconds: float) -> str:
    """Human countdown like '1h 01m 01s', '2m 05s', '59s'."""
    total = max(0, int(seconds))
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h}h {m:02d}m {s:02d}s"
    if m:
        return f"{m}m {s:02d}s"
    return f"{s}s"


def upcoming(now, compute_for_day):
    """Yield (name, datetime) for each prayer strictly after `now`, day by day.

    `compute_for_day(day)` returns a PrayerTimes mapping.
    """
    day = now.date()
    while True:
        pt = compute_for_day(day)
        for name in PRAYER_SEQUENCE:
            if pt[name] > now:
                yield name, pt[name]
        day = day + timedelta(days=1)


def notify(title: str, message: str) -> bool:
    """Best-effort desktop notification. Returns True if one was sent."""
    try:
        if sys.platform == "darwin" and shutil.which("osascript"):
            script = (
                f'display notification "{message}" with title "{title}"'
            )
            subprocess.run(["osascript", "-e", script], timeout=5,
                           capture_output=True, check=False)
            return True
        if shutil.which("notify-send"):
            subprocess.run(["notify-send", title, message], timeout=5,
                           capture_output=True, check=False)
            return True
    except Exception:
        pass
    return False


def run_watch(upcoming_prayers, clock, sleep, stream=sys.stdout, fmt="24h",
              notify_fn=None, interval=1.0, max_prayers=None):
    """Show a live countdown and announce prayers as they arrive.

    All side effects (time, sleeping, output, notifications) are injected so
    the loop can be tested deterministically.
    """
    current_name, current_dt = next(upcoming_prayers)
    announced = 0
    while True:
        now = clock()
        remaining = (current_dt - now).total_seconds()
        if remaining <= 0:
            stream.write(
                f"{CLEAR_LINE}\a\u2713 {LABELS[current_name]} time — "
                f"{fmt_time(current_dt, fmt)}\n"
            )
            stream.flush()
            if notify_fn:
                notify_fn(f"{LABELS[current_name]} time",
                          f"It is {fmt_time(current_dt, fmt)} — {LABELS[current_name]}")
            announced += 1
            if max_prayers is not None and announced >= max_prayers:
                return announced
            current_name, current_dt = next(upcoming_prayers)
            continue
        stream.write(
            f"{CLEAR_LINE}{LABELS[current_name]:<8} at "
            f"{fmt_time(current_dt, fmt)}  in {countdown(remaining)}"
        )
        stream.flush()
        sleep(interval)
