#!/usr/bin/env python3
"""Refresh data/ from the public VPSGrade API (CC BY 4.0). Standard library only."""
import csv, json, os, sys, urllib.request

BASE = "https://vpsgrade.com"
UA = {"User-Agent": "vpsgrade-vps-prices dataset updater (+https://github.com/DigitalPritam1/vpsgrade-vps-prices)"}
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


def get(path):
    req = urllib.request.Request(BASE + path, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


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
