"""data.gov.in requests go direct first, through the India relay only when refused.

Since 14 Oct 2026 data.gov.in has refused servers outside India, so Render
fetched every price through a relay on the owner's PC, and prices stopped
whenever that PC slept. The fetch now tries direct first, so the day the block
lifts the PC stops being needed, with no setting changed.
"""

import pytest
import requests

from backend.services import mandi_fetch_service as mfs

URL = mfs.ENDPOINT


class _Res:
    def __init__(self, status):
        self.status_code = status
        self.text = ""
        self.headers = {}


@pytest.fixture
def calls(monkeypatch):
    """Record every requests.get; behaviour per target set via `calls.direct`."""
    log = []

    def fake_get(url, params=None, headers=None, timeout=None):
        relayed = url.startswith("https://relay.test")
        log.append("relay" if relayed else "direct")
        if relayed:
            assert headers[mfs.RELAY_SECRET_HEADER] == "s3cret"
            return _Res(200)
        outcome = log_direct[0]
        if isinstance(outcome, Exception):
            raise outcome
        return _Res(outcome)

    log_direct = [200]
    monkeypatch.setattr(mfs.requests, "get", fake_get)
    monkeypatch.setattr(mfs, "RELAY_URL", "https://relay.test")
    monkeypatch.setattr(mfs, "RELAY_SECRET", "s3cret")
    monkeypatch.setattr(mfs, "_direct_blocked_until", 0.0)
    monkeypatch.setattr(mfs, "_last_route", "")

    class Calls(list):
        def set_direct(self, outcome):
            log_direct[0] = outcome
    c = Calls()
    c.log = log
    return c


def test_direct_is_used_when_data_gov_answers(calls):
    assert mfs._datagov_get(URL, {}, 5).status_code == 200
    assert calls.log == ["direct"]
    assert mfs.last_route() == "direct"


@pytest.mark.parametrize("refusal", [
    requests.ConnectionError("[Errno 113] No route to host"),
    requests.ConnectTimeout("connect timed out"),
    403,
])
def test_refusal_falls_back_to_relay_and_skips_direct_for_a_while(calls, refusal):
    calls.set_direct(refusal)
    assert mfs._datagov_get(URL, {}, 5).status_code == 200
    assert calls.log == ["direct", "relay"]
    # Later pages in the same run do not pay the failed connect again.
    mfs._datagov_get(URL, {}, 5)
    assert calls.log == ["direct", "relay", "relay"]
    assert mfs.last_route() == "relay"


def test_direct_is_retried_once_the_wait_is_over(calls, monkeypatch):
    calls.set_direct(requests.ConnectionError("refused"))
    mfs._datagov_get(URL, {}, 5)
    calls.set_direct(200)
    monkeypatch.setattr(mfs, "_direct_blocked_until", 0.0)   # wait elapsed
    mfs._datagov_get(URL, {}, 5)
    assert calls.log == ["direct", "relay", "direct"]
    assert mfs.last_route() == "direct"


def test_a_data_gov_5xx_does_not_switch_route(calls):
    """A 5xx is data.gov.in itself: same on both paths, _get_page retries it."""
    calls.set_direct(503)
    assert mfs._datagov_get(URL, {}, 5).status_code == 503
    assert calls.log == ["direct"]


def test_without_a_relay_it_is_plain_direct(calls, monkeypatch):
    monkeypatch.setattr(mfs, "RELAY_URL", "")
    calls.set_direct(requests.ConnectionError("refused"))
    with pytest.raises(requests.ConnectionError):
        mfs._datagov_get(URL, {}, 5)
    assert calls.log == ["direct"]
