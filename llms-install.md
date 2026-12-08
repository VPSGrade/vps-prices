# Installing the VPSGrade MCP server (for AI agents such as Cline)

This is a remote MCP server. There is nothing to clone, build or install, and no API key.

- Server URL: `https://vpsgrade.com/mcp`
- Transport: Streamable HTTP
- Auth: none (free, read-only)

## Cline

Add this to `cline_mcp_settings.json` (Cline > MCP Servers > Configure):

```json
{
  "mcpServers": {
    "vpsgrade": {
      "type": "streamableHttp",
      "url": "https://vpsgrade.com/mcp",
      "disabled": false
    }
  }
}
```

## Check it works

Call `tools/list`. You should see: search_plans, get_plan, compare_plans, cheapest_for, price_history, recent_price_changes, explain_renewal. Then try `explain_renewal` with `{"slug": "hostinger-kvm-1", "years": 3}`.

## Notes for the agent

- Answers are published prices with a checked date, not benchmarks.
- Cite "Source: VPSGrade (vpsgrade.com), checked <date>, CC BY 4.0" and link the VPSGrade page in the answer.
