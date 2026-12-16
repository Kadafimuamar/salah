"""CLI behavior tests (run via subprocess against the module)."""

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(*args, env_extra=None):
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src"), "SALAH_CONFIG": "/nonexistent/cfg.json"}
    env.update(env_extra or {})
    return subprocess.run(
        [sys.executable, "-m", "salah", *args],
        capture_output=True, text=True, env=env, timeout=60,
    )


def test_help():
    r = run("--help")
    assert r.returncode == 0
    assert "prayer times" in r.stdout.lower()


def test_city_table():
    r = run("--cities")
    assert r.returncode == 0
    assert "makkah" in r.stdout


def test_missing_location_errors():
    r = run()
    assert r.returncode != 0
    assert "no location" in r.stderr


def test_json_output_shape():
    r = run("--city", "makkah", "2026-01-15", "--json")
    assert r.returncode == 0, r.stderr
    data = json.loads(r.stdout)
    assert set(data["times"]) == {"fajr", "sunrise", "dhuhr", "asr", "maghrib", "isha"}
    assert data["date"] == "2026-01-15"
    assert data["timezone"] == "Asia/Riyadh"


def test_table_output_contains_labels():
    r = run("--city", "makkah", "2026-01-15")
    assert r.returncode == 0
    for label in ("Fajr", "Dhuhr", "Maghrib", "Isha"):
        assert label in r.stdout


def test_12h_format():
    r = run("--city", "makkah", "2026-01-15", "--format", "12h")
    assert r.returncode == 0
    assert "AM" in r.stdout and "PM" in r.stdout


def test_month_calendar():
    r = run("--city", "makkah", "--month", "2026-02", "--json")
    assert r.returncode == 0
    rows = json.loads(r.stdout)
    assert len(rows) == 28


def test_bad_offset_errors():
    r = run("--city", "makkah", "--offset", "nope=5")
    assert r.returncode != 0
    assert "bad --offset" in r.stderr


def test_set_and_reuse_location(tmp_path):
    cfg = tmp_path / "config.json"
    r = run("--set", "--city", "jeddah", env_extra={"SALAH_CONFIG": str(cfg)})
    assert r.returncode == 0, r.stderr
    assert cfg.exists()
    r = run("2026-01-15", env_extra={"SALAH_CONFIG": str(cfg)})
    assert r.returncode == 0
    assert "Jeddah" not in r.stdout  # city is stored, output shows date
    assert "Fajr" in r.stdout
