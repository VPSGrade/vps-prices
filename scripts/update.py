#!/usr/bin/env python3
"""Refresh data/ from the public VPSGrade API (CC BY 4.0). Standard library only."""
import csv, json, os, sys, time, urllib.error, urllib.request

BASE = "https://vpsgrade.com"
UA = {"User-Agent": "vps-prices dataset updater (+https://github.com/VPSGrade/vps-prices)"}
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


TRIES = 4
WAIT = (15, 30, 60)  # seconds before attempts 2, 3 and 4


def get(path):
    """Fetch BASE + path, retrying network errors, timeouts, 429 and 5xx."""
    for attempt in range(1, TRIES + 1):
        req = urllib.request.Request(BASE + path, headers=UA)
        try:
            with urllib.request.urlopen(req, timeout=45) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                raise
            err = f"HTTP {e.code}"
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            err = str(getattr(e, "reason", e))
        if attempt == TRIES:
            sys.exit(f"{path}: failed after {TRIES} tries ({err})")
        wait = WAIT[attempt - 1]
        print(f"{path}: attempt {attempt} failed ({err}), retrying in {wait}s", flush=True)
        time.sleep(wait)


def main():
    os.makedirs(ROOT, exist_ok=True)
    plans_csv = get("/data/vps-prices.csv")
    with open(os.path.join(ROOT, "vps-prices.csv"), "wb") as f:
        f.write(plans_csv)

    plans = json.loads(get("/wp-json/vg/v1/plans?limit=200"))
    items = plans.get("plans") or plans.get("data") or []
    if isinstance(plans.get("meta"), dict):
        plans["meta"].pop("generated", None)
    with open(os.path.join(ROOT, "plans.json"), "w", encoding="utf-8") as f:
        json.dump(plans, f, ensure_ascii=False, indent=1, sort_keys=True)

    cols = ["slug", "d", "price_first", "price_renew", "currency", "term_months",
            "source_type", "source_label", "source_name", "source_url", "verified", "note"]
    rows = []
    for p in items:
        slug = p.get("slug")
        if not slug:
            continue
        h = json.loads(get("/wp-json/vg/v1/price-history/" + slug))
        for pt in h.get("points", []):
            row = {c: pt.get(c) for c in cols}
            row["slug"] = slug
            rows.append(row)
    rows.sort(key=lambda r: (r["slug"], r["d"] or "", r["source_type"] or ""))
    with open(os.path.join(ROOT, "price-history.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(f"plans: {len(items)}  history points: {len(rows)}")
    if not items or not rows:
        sys.exit("empty data, refusing to overwrite")


if __name__ == "__main__":
    main()
