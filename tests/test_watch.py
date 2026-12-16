"""Tests for live countdown mode."""

import io
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from salah.methods import get_method
from salah.times import compute
from salah.watch import countdown, run_watch, upcoming

TZ = ZoneInfo("Asia/Riyadh")


def _compute_for_day(day):
    return compute(day, 21.4225, 39.8262, TZ, get_method("makkah"))


def test_countdown_formats():
    assert countdown(59) == "59s"
    assert countdown(0) == "0s"
    assert countdown(125) == "2m 05s"
    assert countdown(3661) == "1h 01m 01s"
    assert countdown(-5) == "0s"


def test_upcoming_starts_after_now_and_rolls_over_midnight():
    now = datetime(2026, 1, 15, 20, 0, tzinfo=TZ)  # after isha
    gen = upcoming(now, _compute_for_day)
    name, dt = next(gen)
    assert name == "fajr"
    assert dt.date() == date(2026, 1, 16)


def test_upcoming_skips_sunrise():
    now = datetime(2026, 1, 15, 4, 0, tzinfo=TZ)
    names = [n for n, _ in (next(upcoming(now, _compute_for_day)) for _ in range(1))]
    assert names == ["fajr"]
    upcoming(now, _compute_for_day).close()
    gen = upcoming(now, _compute_for_day)
    seq = [next(gen)[0] for _ in range(6)]
    assert "sunrise" not in seq
    assert seq[:2] == ["fajr", "dhuhr"]


def test_run_watch_prints_countdown_and_announces(tmp_path=None):
    target = datetime(2026, 1, 15, 12, 0, tzinfo=TZ)
    prayers = iter([("dhuhr", target), ("asr", target + timedelta(hours=3))])
    t = [target - timedelta(seconds=3)]

    def clock():
        return t[0]

    def sleep(_):
        t[0] += timedelta(seconds=1)

    stream = io.StringIO()
    notes = []
    announced = run_watch(prayers, clock, sleep, stream=stream, fmt="24h",
                          notify_fn=lambda title, msg: notes.append(title),
                          interval=1.0, max_prayers=2)

    out = stream.getvalue()
    assert announced == 2
    assert "Dhuhr" in out and "Asr" in out
    assert out.count("time") >= 2
    assert notes == ["Dhuhr time", "Asr time"]


def test_run_watch_no_notify():
    target = datetime(2026, 1, 15, 12, 0, tzinfo=TZ)
    prayers = iter([("dhuhr", target)])
    t = [target - timedelta(seconds=1)]
    stream = io.StringIO()
    run_watch(prayers, lambda: t[0], lambda _: t.__setitem__(0, t[0] + timedelta(seconds=2)),
              stream=stream, notify_fn=None, max_prayers=1)
    assert "Dhuhr time" in stream.getvalue()
