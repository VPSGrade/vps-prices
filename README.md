# VPSGrade VPS Prices: MCP server, API and open data

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24985983.svg)](https://doi.org/10.5281/zenodo.24985983) [![VPSGrade MCP connector](https://glama.ai/mcp/connectors/com.vpsgrade/vps-prices/badges/score.svg)](https://glama.ai/mcp/connectors/com.vpsgrade/vps-prices) [![mcptry](https://mcptry.com/badge/com.vpsgrade/vps-prices)](https://mcptry.com/servers/com.vpsgrade/vps-prices) [![MCP Registry](https://img.shields.io/badge/MCP%20Registry-com.vpsgrade%2Fvps--prices-0A1A3A)](https://registry.modelcontextprotocol.io/v0/servers?search=com.vpsgrade) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-vpsgrade%2Fvps--prices-F5B700)](https://huggingface.co/datasets/vpsgrade/vps-prices) [![License: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)

The independent price index for VPS and cloud servers. Compare VPS plans by their **true 1 to 3 year cost**, including the promo term and the renewal price, with **dated price history back to 2023**. Free, read-only, no API key.

- **MCP server:** `https://vpsgrade.com/mcp` (Streamable HTTP, no auth)
- **Official MCP Registry:** `com.vpsgrade/vps-prices`
- **Docs and install steps:** https://vpsgrade.com/ai/
- **REST API (OpenAPI 3.1):** https://vpsgrade.com/openapi.json
- **Open data (this repo, updated daily):** [`data/`](data/)
- **Licence:** data CC BY 4.0, code MIT

Plans tracked today: Hetzner CX23, Hostinger KVM 1 and KVM 2, Vultr Regular 1 GB, DigitalOcean Basic 1 GB, OVHcloud VPS-1, Contabo Cloud VPS 4, Kamatera 1 vCPU 1 GB, RackNerd 1 GB KVM, InterServer 1 Slice.

> These are **published prices** read from official provider pages, provider APIs and web archives. They are not benchmarks or tests.

## Use it from an AI assistant (MCP)

**Claude Code**

```bash
claude mcp add --transport http vpsgrade https://vpsgrade.com/mcp
```

**Claude Desktop / claude.ai:** Settings, Connectors, Add custom connector, URL `https://vpsgrade.com/mcp`.

**Cursor, VS Code, Windsurf and other clients** (`mcp.json`):

```json
{
  "mcpServers": {
    "vpsgrade": { "url": "https://vpsgrade.com/mcp" }
  }
}
```

**ChatGPT:** developer mode, add a connector with the URL `https://vpsgrade.com/mcp`.

### Tools

| Tool | What it does |
|---|---|
| `search_plans` | Find plans by budget, RAM, vCPU, region and use case |
| `get_plan` | One plan: first price, term, renewal, specs, terms and sources |
| `compare_plans` | Up to 6 plans side by side, true cost over 1 to 3 years, USD, EUR or INR |
| `cheapest_for` | Lowest total cost for a given RAM, vCPU and number of years |
| `price_history` | Dated price points, each with its source link (2023 to now) |
| `recent_price_changes` | Real price changes in the last N days |
| `explain_renewal` | What you pay first, the month the price jumps, and the total |

### Try asking

- "What will Hostinger KVM 1 cost me over 3 years, and when does the price jump?"
- "Cheapest VPS with 4 GB RAM and 2 vCPU over 3 years, in EUR."
- "Compare Hetzner CX23, Vultr Regular 1 GB and DigitalOcean Basic 1 GB."

## Agent Skill

[`skills/choose-a-vps/`](skills/choose-a-vps/) is an [Agent Skill](https://agentskills.io) that teaches an AI agent to pick a VPS from this data: it works out RAM, vCPU, budget, region and years, queries the API or MCP server, and reports first price, term, renewal, 3-year cost, checked date and the VPSGrade page.

**Claude Code:** copy the folder into `~/.claude/skills/` (all projects) or a project's `.claude/skills/`:

```bash
git clone https://github.com/VPSGrade/vps-prices.git
cp -r vps-prices/skills/choose-a-vps ~/.claude/skills/
```

Other agents that read the Agent Skills format can load the same folder. The helper `scripts/vps_plans.py` (Python 3 stdlib) prints a plan table:

```bash
python3 skills/choose-a-vps/scripts/vps_plans.py --min-ram 4 --region eu --currency EUR --sort y3
```

## Try it on Glama

The server is listed on Glama: [VPSGrade VPS prices on Glama](https://glama.ai/mcp/connectors/com.vpsgrade/vps-prices). There you can browse its tools, check its quality score, and test it online with the [MCP Inspector](https://glama.ai/mcp/inspector) before adding it to your client.

## REST API

Base: `https://vpsgrade.com/wp-json/vg/v1/`

| Endpoint | Returns |
|---|---|
| `GET /plans` | All plans. Filters: `max_price`, `min_ram`, `min_vcpu`, `region`, `currency`, `sort`, `limit` |
| `GET /plans/{slug}` | One plan in full |
| `GET /price-history/{slug}` | Every dated price point with its source |
| `GET /changes?days=90` | Recent real price changes |
| `GET /providers` | Providers with plan counts and review links |
| `GET /compare?p=a,b&y=3&cur=USD` | True cost comparison |

```bash
curl "https://vpsgrade.com/wp-json/vg/v1/plans?min_ram=4&sort=y3&currency=EUR"
```

CORS is open, responses are cached for 5 minutes, and the rate limit is 60 requests a minute per IP.

## Data in this repo

| File | Contents |
|---|---|
| [`data/vps-prices.csv`](data/vps-prices.csv) | One row per plan: first price, term, renewal, 3-year cost, specs, terms, score, checked date, review link |
| [`data/price-history.csv`](data/price-history.csv) | Every dated price point with `source_type` (check, api, archive), source link and notes |
| [`data/plans.json`](data/plans.json) | The full `/plans` API response |

A GitHub Action refreshes these files every day from the public API ([`scripts/update.py`](scripts/update.py)).

**Where the history comes from:** our own checks of official pricing pages, provider public APIs (Vultr, OVHcloud, Hetzner), and archived list prices from the Internet Archive and Common Crawl. Gaps stay gaps; nothing is estimated. Archived prices can be for a different contract length or an earlier plan of the same tier, and the `note` column says so.

## n8n templates

Import any file below into n8n (Workflows, Import from file). Each one has a **Settings (edit me)** node and a setup note on the canvas. No VPSGrade API key needed.

| Template | What it does | You connect |
|---|---|---|
| [`n8n/vps-renewal-price-alert.json`](n8n/vps-renewal-price-alert.json) | Alert when a VPS price or renewal changes | Email, Slack or Telegram |
| [`n8n/track-3-year-vps-costs-google-sheets.json`](n8n/track-3-year-vps-costs-google-sheets.json) | Weekly row per plan (first price, term, renewal, 3-year cost) in a Google Sheet, no duplicate rows per week | Google Sheets |
| [`n8n/weekly-cheapest-vps-digest-slack.json`](n8n/weekly-cheapest-vps-digest-slack.json) | Weekly cheapest VPS by 3-year cost per RAM tier (1, 2, 4, 8 GB), posted only when it changes | Slack |
| [`n8n/vps-cost-assistant-ai-agent-mcp.json`](n8n/vps-cost-assistant-ai-agent-mcp.json) | Chat assistant (AI Agent) that answers price questions through the VPSGrade MCP server, always with source and checked date | A chat model (Anthropic or any other) |

## Citing

Please cite the VPSGrade page, not this repo's raw files, and always give the checked date:

> Source: VPSGrade (vpsgrade.com), checked 2026-12-08. CC BY 4.0.

See [`CITATION.cff`](CITATION.cff).

## Contact

Report a wrong price: https://vpsgrade.com/contact/ or hello@vpsgrade.com
