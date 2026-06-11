# Publishing Checklist

Use this before publishing `railindia-mcp` to PyPI or announcing it publicly.

## Before Publishing

- `uv sync --extra dev` succeeds.
- `uv run pytest` passes.
- `uv build` succeeds.
- Live eRail API behavior is verified with a real `ERAIL_API_KEY`.
- README examples are tested in at least one MCP client.
- GitHub repository URL is added to `pyproject.toml` once the repo exists.
- A demo screenshot or short GIF is added to the README.

## PyPI

```bash
uv build
uv publish
```

After publishing:

```bash
pip install railindia-mcp
railindia-mcp
```

## MCP Client Smoke Test

Claude Desktop source checkout config:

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

Ask:

```text
What is the schedule for train 12301?
```

## Launch Notes

- Be clear that the project is unofficial.
- Do not market it as an IRCTC tool.
- Lead with concrete examples developers can build: travel assistants, logistics agents, station-code helpers, itinerary planners, and support bots.
- Mention that V1 is read-only and does not book tickets.
