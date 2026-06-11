# eRail API Contract

`railindia-mcp` is an unofficial MCP wrapper around the eRail API. The API host was unavailable during the first build, so this contract captures the expected V1 integration shape from the original build brief. Each endpoint must be manually verified once eRail is available again.

Base URL:

```text
http://api.erail.in
```

Authentication:

```text
key=<ERAIL_API_KEY>
```

## Endpoints

| MCP tool | Method | Endpoint | Query params |
|---|---:|---|---|
| `train_schedule` | GET | `/train/` | `trainNo`, `key` |
| `pnr_status` | GET | `/pnr-status/` | `pnr`, `key` |
| `seat_availability` | GET | `/seat-availability/` | `trainNo`, `stnFrom`, `stnTo`, `date`, `class`, `key` |
| `trains_between_stations` | GET | `/trains-between-stations/` | `stnFrom`, `stnTo`, `date`, `key` |
| `station_info` | GET | `/station/` | `stnName`, `key` |

## Input Rules

- Train numbers must be exactly 5 digits.
- PNRs must be exactly 10 digits.
- Station codes must be 2-5 alphanumeric characters and are normalized to uppercase.
- Dates must use `DD-MM-YYYY`.
- Travel class must be one of `SL`, `3A`, `2A`, `1A`, or `CC`.

## Response Shape

Successful tool response:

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

The `key` value is never included in the returned `query`.

## Manual Verification Checklist

When eRail is available again:

1. Register for an API key.
2. Add `ERAIL_API_KEY` to `.env`.
3. Run `uv run pytest`.
4. Run `fastmcp dev src/railindia_mcp/server.py:mcp`.
5. Test all five tools with known values.
6. Update this document if endpoint paths, query names, or response formats differ from the current contract.
