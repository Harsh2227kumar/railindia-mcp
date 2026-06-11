# Contributing

Thanks for helping make `railindia-mcp` better.

## Local Setup

```bash
uv sync --extra dev
uv run pytest
```

## Development Notes

- Keep the project unofficial. Do not use IRCTC or Indian Railways branding in a way that implies affiliation.
- Do not add scraping, login automation, captcha handling, or ticket-booking flows.
- Return structured errors instead of raising exceptions from MCP tools.
- Add mocked tests for every new API call. Live eRail tests should remain manual because they require an API key and network availability.

## Pull Request Checklist

- Tests pass with `uv run pytest`.
- README or docs are updated for user-facing changes.
- New tools include validation and helpful docstrings.
- API keys, PNRs, and real passenger data are never committed.
