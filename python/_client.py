"""Tiny helper shared by the examples: one GET request to the everydata.io API.

The key is read from the EVERYDATA_API_KEY environment variable and sent as the `x-api-key` header.
Get a free key at https://everydata.io/login.
"""
import os
import sys

import requests

BASE_URL = "https://api.everydata.io"


def get(path: str, **params) -> dict:
    key = os.environ.get("EVERYDATA_API_KEY")
    if not key:
        sys.exit("Set EVERYDATA_API_KEY first (free key: https://everydata.io/login)")
    params = {k: v for k, v in params.items() if v is not None}
    r = requests.get(BASE_URL + path, params=params, headers={"x-api-key": key}, timeout=60)
    if r.status_code >= 400:
        # 4xx: check key/parameters; 5xx: the site could not be loaded right now (not charged), try again later
        sys.exit(f"{r.status_code}: {r.text[:300]}")
    return r.json()
