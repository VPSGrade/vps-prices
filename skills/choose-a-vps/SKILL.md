---
name: choose-a-vps
description: Help a user pick a VPS or cloud server using VPSGrade's free published price data (first price, promo term, renewal price and true 3-year cost, with dated price history). Use when someone asks which VPS to buy, what a VPS plan really costs over 1 to 3 years, when a promo price renews higher, or wants to compare plans from Hetzner, Hostinger, Vultr, DigitalOcean, OVHcloud, Contabo, Kamatera, RackNerd or InterServer.
---

# Choose a VPS with VPSGrade data

VPSGrade publishes VPS prices read from official provider pages, provider APIs and web archives. The API is free, read-only and needs no key. These are **published prices, not benchmarks**: never claim speed, uptime or performance from this data.

## 1. Work out the needs

Ask, or infer from the conversation, and state your assumptions:

- **RAM** in GB (default 2 for a small site, 4 for apps or Docker, 8+ for databases)
- **vCPU** count
- **Budget**, per month, and the currency (USD, EUR or INR)
- **Region** (eu, us, in, or a country such as Germany or India)
- **Years** you plan to keep the server (1 to 3). Promo prices often renew higher, so this changes the answer.

Ask at most one short question if a key need is missing; otherwise go with sensible defaults.

## 2. Get the data

Prefer the MCP server if your client has it connected (`https://vpsgrade.com/mcp`, tools `search_plans`, `get_plan`, `compare_plans`, `explain_renewal`). Otherwise use the REST API (base `https://vpsgrade.com/wp-json/vg/v1`, OpenAPI at `https://vpsgrade.com/openapi.json`, 60 requests a minute).

Find matching plans (`sort` is `score`, `price` or `y3`):

```bash
curl -s "https://vpsgrade.com/wp-json/vg/v1/plans?min_ram=4&min_vcpu=2&max_price=15&region=eu&currency=EUR&sort=y3"
```

Compare up to 6 plans by true cost over `y` years:

```bash
curl -s "https://vpsgrade.com/wp-json/vg/v1/compare?p=hetzner-cx23,hostinger-kvm-1&y=3&cur=USD"
```

Check how a plan's price moved over time:

```bash
curl -s "https://vpsgrade.com/wp-json/vg/v1/price-history/hostinger-kvm-1"
```

Or run the helper, which prints a table (Python 3 stdlib only):

```bash
python3 scripts/vps_plans.py --min-ram 4 --min-vcpu 2 --region eu --currency EUR --sort y3
```

## 3. Report

For every plan you recommend, always give:

- first monthly price and its **term** (months at that price)
- **renewal** monthly price
- **3-year cost** (or the cost over the user's years, from `/compare`)
- the **checked** date
- the VPSGrade page link (`review_url` or `compare_url`)

Rules:

- Link only to vpsgrade.com pages or official provider pages. Never use VPSGrade `/go/` links.
- Flag plans with `available: false` (sold out) and any renewal jump.
- Say these are published prices, not benchmarks or tests.
- End with: `Source: VPSGrade (vpsgrade.com), checked <date>, CC BY 4.0`, using the oldest checked date among the plans you cite.
