import httpx
import pytest
import respx

from railindia_mcp.api import BASE_URL, RailIndiaClient


@pytest.mark.asyncio
@respx.mock
async def test_train_schedule_sends_expected_params() -> None:
    route = respx.get(f"{BASE_URL}/train/").mock(
        return_value=httpx.Response(200, json={"train": "ok"})
    )
    client = RailIndiaClient(api_key="secret")

    result = await client.train_schedule("12301")

    assert result["ok"] is True
    assert result["endpoint"] == "/train/"
    assert result["data"] == {"train": "ok"}
    request = route.calls.last.request
    assert request.url.params["trainNo"] == "12301"
    assert request.url.params["key"] == "secret"


@pytest.mark.asyncio
@respx.mock
async def test_pnr_status_sends_expected_params() -> None:
    route = respx.get(f"{BASE_URL}/pnr-status/").mock(
        return_value=httpx.Response(200, json={"pnr": "ok"})
    )
    client = RailIndiaClient(api_key="secret")

    result = await client.pnr_status("1234567890")

    assert result["data"] == {"pnr": "ok"}
    assert route.calls.last.request.url.params["pnr"] == "1234567890"


@pytest.mark.asyncio
@respx.mock
async def test_seat_availability_sends_expected_params() -> None:
    route = respx.get(f"{BASE_URL}/seat-availability/").mock(
        return_value=httpx.Response(200, json={"available": True})
    )
    client = RailIndiaClient(api_key="secret")

    result = await client.seat_availability("12301", "NDLS", "HWH", "25-06-2026", "SL")

    params = route.calls.last.request.url.params
    assert result["data"] == {"available": True}
    assert params["trainNo"] == "12301"
    assert params["stnFrom"] == "NDLS"
    assert params["stnTo"] == "HWH"
    assert params["date"] == "25-06-2026"
    assert params["class"] == "SL"


@pytest.mark.asyncio
@respx.mock
async def test_trains_between_stations_sends_expected_params() -> None:
    route = respx.get(f"{BASE_URL}/trains-between-stations/").mock(
        return_value=httpx.Response(200, json={"trains": []})
    )
    client = RailIndiaClient(api_key="secret")

    result = await client.trains_between_stations("NGP", "BCT", "25-06-2026")

    params = route.calls.last.request.url.params
    assert result["data"] == {"trains": []}
    assert params["stnFrom"] == "NGP"
    assert params["stnTo"] == "BCT"
    assert params["date"] == "25-06-2026"


@pytest.mark.asyncio
@respx.mock
async def test_station_info_sends_expected_params() -> None:
    route = respx.get(f"{BASE_URL}/station/").mock(
        return_value=httpx.Response(200, json={"stations": []})
    )
    client = RailIndiaClient(api_key="secret")

    result = await client.station_info("nagpur")

    assert result["data"] == {"stations": []}
    assert route.calls.last.request.url.params["stnName"] == "nagpur"


@pytest.mark.asyncio
async def test_missing_api_key_returns_structured_error() -> None:
    client = RailIndiaClient(api_key="")

    result = await client.train_schedule("12301")

    assert result["error"]["code"] == "missing_api_key"
    assert "ERAIL_API_KEY" in result["error"]["message"]


@pytest.mark.asyncio
@respx.mock
async def test_bad_status_returns_structured_error() -> None:
    respx.get(f"{BASE_URL}/train/").mock(return_value=httpx.Response(403, json={"bad": True}))
    client = RailIndiaClient(api_key="secret")

    result = await client.train_schedule("12301")

    assert result["error"]["code"] == "bad_status"


@pytest.mark.asyncio
@respx.mock
async def test_non_json_returns_structured_error() -> None:
    respx.get(f"{BASE_URL}/train/").mock(return_value=httpx.Response(200, text="<html>bad</html>"))
    client = RailIndiaClient(api_key="secret")

    result = await client.train_schedule("12301")

    assert result["error"]["code"] == "invalid_json"


@pytest.mark.asyncio
@respx.mock
async def test_timeout_returns_structured_error() -> None:
    respx.get(f"{BASE_URL}/train/").mock(side_effect=httpx.TimeoutException("slow"))
    client = RailIndiaClient(api_key="secret")

    result = await client.train_schedule("12301")

    assert result["error"]["code"] == "request_timeout"
