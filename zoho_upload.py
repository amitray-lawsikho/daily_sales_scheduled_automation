"""Report files into Zoho WorkDrive (Amit, 17 Dec 2026: the move off Google; files go into the matching Amit folders in Zoho).

The upload goes through the Calling project's edge function `zoho-sheets?action=upload`, which holds the WorkDrive grant;
this side only sends the file with the Calling service key (CALL_SUPABASE_KEY, never printed). A file with the same name
in that folder is replaced."""
from __future__ import annotations

import os
import time
import urllib.parse

import requests

FN = "https://ybkldfcilvibryoxcuvq.supabase.co/functions/v1/zoho-sheets"


def upload(path: str, folder: str, name: str | None = None, sub: str = "") -> str:
    key = os.environ.get("CALL_SUPABASE_KEY", "").strip()
    if not key:
        raise RuntimeError("CALL_SUPABASE_KEY is not set")
    name = name or os.path.basename(path)
    q = {"action": "upload", "folder": folder, "name": name}
    if sub:
        q["sub"] = sub
    with open(path, "rb") as f:
        data = f.read()
    last = ""
    for i in range(3):
        r = requests.post(FN + "?" + urllib.parse.urlencode(q), data=data, timeout=300,
                          headers={"x-zs-token": key, "Content-Type": "application/octet-stream"})
        if r.ok and r.json().get("ok"):
            return r.json().get("link") or ""
        last = f"{r.status_code} {r.text[:200]}"
        time.sleep(5 * (i + 1))
    raise RuntimeError(f"Zoho upload of {name} failed: {last}")
