#!/usr/bin/env python3
"""Refresh the mirrored dataset from the upstream endpoints.

No credentials needed — both endpoints are public.

This copies the published files rather than rebuilding the CSV from the JSON.
That is deliberate: the upstream site already decides how a record serialises
(which of several prices counts as the lowest, how duplicate source publishers
collapse), and a mirror that re-implements those rules drifts from what it
mirrors. The first draft of this script did re-derive the CSV and silently
dropped 22 price values.

    python3 scripts/refresh.py
"""

import csv
import io
import json
import pathlib
import sys
import urllib.request

BASE = "https://latenteast.com/data"
OUT = pathlib.Path(__file__).resolve().parent.parent / "data"

REQUIRED_COLUMNS = {
    "name", "url", "lab", "releaseDate", "accessType", "license",
    "contextWindow", "lastVerifiedAt", "sourceUrls",
}


def fetch(path):
    with urllib.request.urlopen(f"{BASE}/{path}", timeout=60) as response:
        return response.read().decode("utf-8")


def main():
    csv_text = fetch("models.csv")
    json_text = fetch("models.json")

    payload = json.loads(json_text)
    rows = list(csv.DictReader(io.StringIO(csv_text)))

    # Refuse to commit a broken snapshot. An upstream deploy that half-renders is
    # worse than a stale mirror, because a stale mirror is visibly stale and a
    # truncated one is not.
    problems = []
    if not rows:
        problems.append("CSV has no rows")
    if rows and not REQUIRED_COLUMNS.issubset(rows[0]):
        problems.append(f"CSV missing columns: {sorted(REQUIRED_COLUMNS - set(rows[0]))}")
    if len(rows) != payload.get("recordCount"):
        problems.append(f"CSV has {len(rows)} rows, JSON claims {payload.get('recordCount')}")
    if problems:
        print("refresh aborted:", "; ".join(problems), file=sys.stderr)
        return 1

    OUT.mkdir(exist_ok=True)
    (OUT / "china_ai_models.csv").write_text(csv_text, encoding="utf-8")
    (OUT / "china_ai_models.json").write_text(json_text, encoding="utf-8")

    licence = payload.get("license", "CC-BY-4.0")
    print(f"{len(rows)} records · snapshot {payload['version'][:10]} · {licence}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
