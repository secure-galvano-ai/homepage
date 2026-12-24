"""Tests fuer die Netzgeduld in clarity_daily.py (seit 24.12.2026). Kein Netz, kein Token.

    py -m pytest _scripts/test_clarity_daily.py -q
"""

from __future__ import annotations

import io
import sys
import urllib.error
import urllib.request
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clarity_daily  # noqa: E402

REQ = urllib.request.Request("https://example.invalid/")


class Antwort(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


def folge(monkeypatch, ereignisse):
    """urlopen liefert der Reihe nach: Exception -> wird geworfen, sonst Antwort-Bytes."""
    aufrufe = []

    def urlopen(_req, timeout):
        e = ereignisse[len(aufrufe)]
        aufrufe.append(timeout)
        if isinstance(e, BaseException):
            raise e
        return Antwort(e)

    monkeypatch.setattr(clarity_daily.urllib.request, "urlopen", urlopen)
    return aufrufe


def test_netzaussetzer_wird_ueberbrueckt(monkeypatch):
    aufrufe = folge(monkeypatch, [urllib.error.URLError("The handshake operation timed out"),
                                  TimeoutError(), b'[{"metricName": "Traffic"}]'])
    pausen = []
    daten = clarity_daily._mit_netzgeduld(REQ, schlafen=pausen.append)
    assert daten == [{"metricName": "Traffic"}]
    assert len(aufrufe) == 3 and pausen == list(clarity_daily.NETZ_PAUSEN_S[:2])


def test_netz_bleibt_weg(monkeypatch):
    n = len(clarity_daily.NETZ_PAUSEN_S) + 1
    aufrufe = folge(monkeypatch, [urllib.error.URLError("weg")] * n)
    with pytest.raises(urllib.error.URLError):
        clarity_daily._mit_netzgeduld(REQ, schlafen=lambda _s: None)
    assert len(aufrufe) == n


def test_http_fehler_ohne_wiederholung(monkeypatch):
    """HTTP-Antworten verbrauchen Kontingent: nie wiederholen."""
    fehler = urllib.error.HTTPError("u", 429, "Too Many Requests", {}, None)
    aufrufe = folge(monkeypatch, [fehler, b"[]"])
    with pytest.raises(urllib.error.HTTPError):
        clarity_daily._mit_netzgeduld(REQ, schlafen=lambda _s: None)
    assert len(aufrufe) == 1
