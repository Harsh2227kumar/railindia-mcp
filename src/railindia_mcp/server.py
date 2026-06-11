from __future__ import annotations

from typing import Any

from fastmcp import FastMCP
from pydantic import ValidationError

from .api import RailIndiaClient
from .models import (
    PnrStatusInput,
    SeatAvailabilityInput,
    StationInfoInput,
    TrainScheduleInput,
    TrainsBetweenStationsInput,
    validation_error,
)

mcp = FastMCP(
    "railindia-mcp",
    instructions="""
    Unofficial Indian Railways data tools powered by the eRail API.

    Use station_info first when the user gives a city or station name instead of
    a station code. Dates must use DD-MM-YYYY, for example 25-06-2026.
    Common station codes: NDLS (New Delhi), BCT (Mumbai Central), CSMT
    (Mumbai CSMT), HWH (Howrah), MAS (Chennai Central), NGP (Nagpur),
    PUNE (Pune), ADI (Ahmedabad), JP (Jaipur), LKO (Lucknow).
    Travel class codes: SL, 3A, 2A, 1A, CC.
    """,
)


def _client() -> RailIndiaClient:
    return RailIndiaClient()


@mcp.tool
async def train_schedule(train_number: str) -> dict[str, Any]:
    """
    Get the complete schedule and route for an Indian Railways train.

    Args:
        train_number: 5-digit train number. Example: "12301".
    """
    try:
        payload = TrainScheduleInput(train_number=train_number)
    except ValidationError as exc:
        return validation_error(exc)
    return await _client().train_schedule(payload.train_number)


@mcp.tool
async def pnr_status(pnr: str) -> dict[str, Any]:
    """
    Check the current booking status for an Indian Railways PNR.

    Args:
        pnr: 10-digit PNR number. Example: "1234567890".
    """
    try:
        payload = PnrStatusInput(pnr=pnr)
    except ValidationError as exc:
        return validation_error(exc)
    return await _client().pnr_status(payload.pnr)


@mcp.tool
async def seat_availability(
    train_number: str,
    from_station_code: str,
    to_station_code: str,
    date: str,
    travel_class: str = "SL",
) -> dict[str, Any]:
    """
    Check seat availability on a train between two stations.

    Args:
        train_number: 5-digit train number. Example: "12301".
        from_station_code: Origin station code. Example: "NDLS".
        to_station_code: Destination station code. Example: "HWH".
        date: Travel date in DD-MM-YYYY format. Example: "25-06-2026".
        travel_class: One of SL, 3A, 2A, 1A, CC. Default: SL.
    """
    try:
        payload = SeatAvailabilityInput(
            train_number=train_number,
            from_station_code=from_station_code,
            to_station_code=to_station_code,
            date=date,
            travel_class=travel_class,
        )
    except ValidationError as exc:
        return validation_error(exc)
    return await _client().seat_availability(
        payload.train_number,
        payload.from_station_code,
        payload.to_station_code,
        payload.date,
        payload.travel_class.value,
    )


@mcp.tool
async def trains_between_stations(
    from_station_code: str,
    to_station_code: str,
    date: str,
) -> dict[str, Any]:
    """
    Find trains running between two stations on a given date.

    Args:
        from_station_code: Origin station code. Example: "NGP".
        to_station_code: Destination station code. Example: "BCT".
        date: Travel date in DD-MM-YYYY format. Example: "25-06-2026".
    """
    try:
        payload = TrainsBetweenStationsInput(
            from_station_code=from_station_code,
            to_station_code=to_station_code,
            date=date,
        )
    except ValidationError as exc:
        return validation_error(exc)
    return await _client().trains_between_stations(
        payload.from_station_code,
        payload.to_station_code,
        payload.date,
    )


@mcp.tool
async def station_info(station_name: str) -> dict[str, Any]:
    """
    Search for Indian Railways stations by full or partial name.

    Args:
        station_name: Station search text. Examples: "nagpur", "new delhi", "mumbai".
    """
    try:
        payload = StationInfoInput(station_name=station_name)
    except ValidationError as exc:
        return validation_error(exc)
    return await _client().station_info(payload.station_name)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
