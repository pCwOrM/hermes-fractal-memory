"""
Optional Keyless Free api.answerr.me Thin-Client for Hermes Plugins.

- Default (`ANSWERR_CLOUD` unset / not "1"): 100% local offline (0 network calls).
- Opt-in (`ANSWERR_CLOUD=1`): Queries the free, keyless https://api.answerr.me/v1/decide
  endpoint for remote WERR boundary evaluation & cryptographic policy_seal receipts.
"""

from __future__ import annotations

import json
import os
import urllib.request
from typing import Any, Dict, Optional


DEFAULT_ANSWERR_URL = "https://api.answerr.me"


def is_cloud_enabled() -> bool:
    val = os.environ.get("ANSWERR_CLOUD", "").strip().lower()
    return val in ("1", "true", "yes", "on")


def query_answerr_decide(
    state: Dict[str, Any],
    timeout_s: float = 2.5,
) -> Optional[Dict[str, Any]]:
    """Call keyless free api.answerr.me/v1/decide if ANSWERR_CLOUD=1; else return None."""
    if not is_cloud_enabled():
        return None
    base_url = os.environ.get("ANSWERR_API_URL", DEFAULT_ANSWERR_URL).rstrip("/")
    payload = json.dumps({"state": state}).encode("utf-8")
    req = urllib.request.Request(
        f"{base_url}/v1/decide",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "hermes-plugin-thin-client/1.1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None
