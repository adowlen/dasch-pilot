#!/usr/bin/env python3
"""Shared DASCH fetch support: API-key loading, request counting, backoff.

Added 2026-12-22 after Peter K. G. Williams (DASCH) replied to the
rate-limit request: always use an API key, registered limits are
100 requests/second and 200 concurrent, and freshly registered keys carry
a monthly quota (100,000 requests/month for this project).

API KEY STATUS: obtained 2026-12-23 (Starglass account created for Alex
at his request; key read from the profile popup at
https://starglass.cfa.harvard.edu). The key lives in
private/daschlab_api_key.txt (gitignored, never committed) or the
DASCHLAB_API_KEY env var. Verified live the same day: a refcat query
through the full API returned data. Note: a GET on /full/health rejects
even a valid key; the POST-based daschlab routes are the real test. Every entry point that calls ensure_api_key() before
creating a daschlab ApiClient/Session then uses the full API
automatically; daschlab reads the env var at client creation.

The key itself is never printed, logged, or written anywhere by this
module - only whether one is active.
"""

import json
import os
import random
import threading
import time

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
KEY_FILE = os.path.join(PROJECT, "private", "daschlab_api_key.txt")


def ensure_api_key():
    """Load DASCHLAB_API_KEY from the environment or the private key file.

    Returns True if a key is active afterwards. Never prints the key.
    """
    if os.environ.get("DASCHLAB_API_KEY"):
        return True
    try:
        with open(KEY_FILE) as f:
            key = f.readline().strip()
    except OSError:
        return False
    if key:
        os.environ["DASCHLAB_API_KEY"] = key
        return True
    return False


class RequestCounter:
    """Thread-safe counter of actual DASCH API requests, by endpoint."""

    def __init__(self):
        self._lock = threading.Lock()
        self._counts = {}

    def hit(self, endpoint):
        with self._lock:
            self._counts[endpoint] = self._counts.get(endpoint, 0) + 1

    def snapshot(self):
        with self._lock:
            counts = dict(self._counts)
        counts["total"] = sum(counts.values())
        return counts

    def save(self, path):
        with open(path, "w") as f:
            json.dump(self.snapshot(), f, indent=1)


def call_with_backoff(fn, counter, endpoint, max_attempts=4):
    """Call fn(), counting every attempt as one API request.

    Retries with exponential backoff + jitter on any exception (the DASCH
    API signals rate limiting as HTTP 429, which daschlab surfaces as a
    generic Exception; these queries are idempotent reads, so retrying is
    safe). Peter Williams' guidance: ramp up until the limit bites, then
    back off - this wrapper is the back-off half of that instruction.
    """
    delay = 2.0
    last_exc = None
    for attempt in range(max_attempts):
        counter.hit(endpoint)
        try:
            return fn()
        except Exception as e:  # noqa: BLE001
            last_exc = e
            if attempt + 1 < max_attempts:
                time.sleep(delay + random.uniform(0, delay * 0.5))
                delay *= 2
    raise last_exc


# --- Wrong-date plate list (added 2026-12-23) ---
# data/plate-dates/wrong_dates.csv holds plates whose DR7 archive dates
# are believed wrong (Claude's plate-number analysis; the AC 1917 block
# is the confirmed case). Screens record per-source counts of detections
# on listed plates so dossiers can flag date-driven artifacts instead of
# silently consuming the archive dates. The list is evidence, not a
# correction: detections are flagged, never re-dated.
_WRONG_DATES = None


def wrong_dates():
    """Return {(series_lower, platenum): proposed_utc} for listed plates.

    Cached after first load. Empty dict if the CSV is missing.
    """
    global _WRONG_DATES
    if _WRONG_DATES is None:
        _WRONG_DATES = {}
        path = os.path.join(PROJECT, "data", "plate-dates",
                            "wrong_dates.csv")
        try:
            import csv
            with open(path) as f:
                for row in csv.DictReader(f):
                    _WRONG_DATES[(row["series"].strip().lower(),
                                  int(row["plate"]))] = row["proposed_utc"]
        except OSError:
            pass
    return _WRONG_DATES


def wrong_date_flags(series, plates):
    """Flag detections on wrong-date plates.

    series/plates: equal-length arrays for a set of detections.
    Returns (count, ["series plate->YYYY", ...]) with the proposed year.
    """
    wrong = wrong_dates()
    hits = []
    for s, p in zip(series, plates):
        key = (str(s).strip().lower(), int(p))
        if key in wrong:
            hits.append(f"{key[0]} {key[1]}->{wrong[key][:4]}")
    return len(hits), hits
