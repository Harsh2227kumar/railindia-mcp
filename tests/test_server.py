import pytest

from railindia_mcp import server


def test_server_imports_and_exposes_mcp() -> None:
    assert server.mcp is not None


@pytest.mark.asyncio
async def test_train_schedule_returns_validation_error() -> None:
    result = await server.train_schedule("bad")

    assert result["error"]["code"] == "invalid_input"


@pytest.mark.asyncio
async def test_tool_function_uses_client(monkeypatch: pytest.MonkeyPatch) -> None:
    class FakeClient:
        async def train_schedule(self, train_number: str):
            return {"ok": True, "train_number": train_number}

    monkeypatch.setattr(server, "_client", lambda: FakeClient())

    result = await server.train_schedule("12301")

    assert result == {"ok": True, "train_number": "12301"}


def test_expected_tool_functions_exist() -> None:
    for name in [
        "train_schedule",
        "pnr_status",
        "seat_availability",
        "trains_between_stations",
        "station_info",
    ]:
        assert hasattr(server, name)


@pytest.mark.asyncio
async def test_expected_tools_are_registered() -> None:
    tools = await server.mcp.list_tools()

    assert {tool.name for tool in tools} == {
        "train_schedule",
        "pnr_status",
        "seat_availability",
        "trains_between_stations",
        "station_info",
    }
