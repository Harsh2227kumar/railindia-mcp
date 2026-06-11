# railindia-mcp

Unofficial MCP server for Indian Railways data. Ask your AI agent about train schedules, PNR status, seat availability, station codes, and trains between stations.

It works with MCP-compatible clients such as Claude Desktop, Cursor, Codex, Windsurf, and VS Code extensions.

> Not affiliated with, endorsed by, or operated by IRCTC or Indian Railways. V1 is read-only and powered by the eRail API.

## Why Use This

India-focused agents need reliable railway primitives: station lookup, train routes, PNR checks, and availability queries. `railindia-mcp` gives developers those capabilities as clean MCP tools instead of making every project rebuild railway API glue from scratch.

Use it to prototype:

- travel planning assistants
- customer support bots
- logistics and route research agents
- station-code lookup helpers
- itinerary enrichment workflows

## Tools

| Tool | What it does |
|---|---|
| `train_schedule` | Get route and timing details for a train number |
| `pnr_status` | Check the current status of a 10-digit PNR |
| `seat_availability` | Check class-wise seat availability for a train/date/route |
| `trains_between_stations` | Find trains between two station codes on a date |
| `station_info` | Search stations by name |

All tools validate inputs and return structured errors instead of crashing.

## Quick Install

```bash
pip install railindia-mcp
```

Set your eRail API key:

```bash
ERAIL_API_KEY=your_key_here
```

The eRail registration site may occasionally be unavailable. The project can still be installed, tested, and developed with mocked responses; live API tests require the key later.

## Claude Desktop Setup

Installed package config:

```json
{
  "mcpServers": {
    "railindia": {
      "command": "railindia-mcp",
      "env": {
        "ERAIL_API_KEY": "your_key_here"
      }
    }
  }
}
```

Source checkout config:

```json
{
  "mcpServers": {
    "railindia": {
      "command": "uv",
      "args": [
        "run",
        "--directory",
        "C:/absolute/path/to/railindia-mcp",
        "railindia-mcp"
      ],
      "env": {
        "ERAIL_API_KEY": "your_key_here"
      }
    }
  }
}
```

Example config files live in `examples/`.

## Example Prompts

- "Find trains from Nagpur to Mumbai on 25-06-2026."
- "What is the schedule for train 12301?"
- "Check PNR 1234567890."
- "Are there 3A seats from NDLS to HWH on 25-06-2026?"
- "What is the station code for Pune?"
- "I want to go from New Delhi to Howrah. Find station codes first, then search trains."

## Development

```bash
uv sync --extra dev
uv run pytest
```

Run the server:

```bash
uv run railindia-mcp
```

Test with FastMCP Inspector:

```bash
fastmcp dev src/railindia_mcp/server.py:mcp
```

## Response Shape

Successful response:

```json
{
  "ok": true,
  "source": "erail",
  "endpoint": "/train/",
  "query": {
    "trainNo": "12301"
  },
  "data": {}
}
```

Error response:

```json
{
  "error": {
    "code": "missing_api_key",
    "message": "ERAIL_API_KEY is not set.",
    "hint": "Get a key from http://api.erail.in/auth/register and set ERAIL_API_KEY."
  }
}
```

## Docs

- API contract: `docs/API_CONTRACT.md`
- Publishing checklist: `docs/PUBLISHING.md`
- Sample prompts: `examples/sample_prompts.md`

## Troubleshooting

- `ERAIL_API_KEY is not set`: add the key to your environment or MCP client config.
- Validation errors: dates must be `DD-MM-YYYY`, PNRs must be 10 digits, train numbers must be 5 digits, and station codes must be 2-5 letters or digits.
- API errors: the server returns structured error objects. Check the `hint` field for the likely next step.
- No data returned: confirm the endpoint is supported by your eRail API account and that the input station codes, class, and date are valid.

## Project Boundaries

`railindia-mcp` intentionally avoids scraping, login automation, captcha handling, ticket booking, and official IRCTC session handling. It is a clean, read-only MCP wrapper around eRail API endpoints.

## License

MIT
