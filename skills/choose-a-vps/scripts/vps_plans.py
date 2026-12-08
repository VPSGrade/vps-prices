#!/usr/bin/env python3
"""Query VPSGrade /plans and print a table. Python 3 stdlib only.

Data: VPSGrade (vpsgrade.com), CC BY 4.0. Published prices, not benchmarks.
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request

API = "https://vpsgrade.com/wp-json/vg/v1/plans"


def main():
    ap = argparse.ArgumentParser(description="List VPS plans from VPSGrade.")
    ap.add_argument("--min-ram", type=float)
    ap.add_argument("--min-vcpu", type=float)
    ap.add_argument("--max-price", type=float, help="max first-term monthly price")
    ap.add_argument("--region", help="eu, us, in, Germany, India ...")
    ap.add_argument("--currency", choices=["USD", "EUR", "INR"])
    ap.add_argument("--sort", choices=["score", "price", "y3"], default="y3")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--json", action="store_true", help="print raw JSON")
    a = ap.parse_args()

    q = {"min_ram": a.min_ram, "min_vcpu": a.min_vcpu, "max_price": a.max_price,
         "region": a.region, "currency": a.currency, "sort": a.sort, "limit": a.limit}
    url = API + "?" + urllib.parse.urlencode({k: v for k, v in q.items() if v is not None})
    req = urllib.request.Request(url, headers={"User-Agent": "vpsgrade-choose-a-vps-skill"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.load(r)
    except Exception as e:
        sys.exit("Request failed: %s" % e)

    if a.json:
        print(json.dumps(data, indent=2))
        return
    plans = data.get("plans", [])
    if not plans:
        print("No plans match. Try relaxing the filters.")
        return

    head = ["Plan", "vCPU", "RAM", "Cur", "First/mo", "Term", "Renew/mo", "3yr", "Avail", "Checked", "Page"]
    rows = []
    for p in plans:
        s, pr = p.get("specs", {}), p.get("price", {})
        rows.append([p.get("name", ""), s.get("vcpu", ""), "%s GB" % s.get("ram_gb", ""),
                     pr.get("currency", ""), pr.get("first_monthly", ""),
                     "%s mo" % pr.get("term_months", ""), pr.get("renew_monthly", ""),
                     pr.get("y3_cost", ""), "yes" if p.get("available") else "no",
                     p.get("checked", ""), p.get("review_url") or p.get("compare_url", "")])
    rows = [[str(c) for c in r] for r in rows]
    w = [max(len(x) for x in col) for col in zip(head, *rows)]
    fmt = "  ".join("{:<%d}" % n for n in w)
    print(fmt.format(*head))
    print(fmt.format(*["-" * n for n in w]))
    for r in rows:
        print(fmt.format(*r))
    oldest = min((p.get("checked") or "9999") for p in plans)
    print("\nPublished prices, not benchmarks.")
    print("Source: VPSGrade (vpsgrade.com), checked %s, CC BY 4.0" % oldest)


if __name__ == "__main__":
    main()
