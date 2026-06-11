from __future__ import annotations

import os
from typing import Any

import httpx
from dotenv import load_dotenv

from .models import RailIndiaError, ToolError, ToolResponse

load_dotenv()

BASE_URL = "http://api.erail.in"
DEFAULT_TIMEOUT = 10.0


class RailIndiaClient:
    def __init__(
        self,
        api_key: str | None = None,
        base_url: str = BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        client: httpx.AsyncClient | None = None,
    ) -> None:
        self.api_key = api_key if api_key is not None else os.getenv("ERAIL_API_KEY")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._client = client

    async def train_schedule(self, train_number: str) -> dict[str, Any]:
        return await self._get(
            endpoint="/train/",
            query={"trainNo": train_number},
        )

    async def pnr_status(self, pnr: str) -> dict[str, Any]:
        return await self._get(
            endpoint="/pnr-status/",
            query={"pnr": pnr},
        )

    async def seat_availability(
        self,
        train_number: str,
        from_station_code: str,
        to_station_code: str,
        date: str,
        travel_class: str,
    ) -> dict[str, Any]:
        return await self._get(
            endpoint="/seat-availability/",
            query={
                "trainNo": train_number,
                "stnFrom": from_station_code,
                "stnTo": to_station_code,
                "date": date,
                "class": travel_class,
            },
        )

    async def trains_between_stations(
        self,
        from_station_code: str,
        to_station_code: str,
        date: str,
    ) -> dict[str, Any]:
        return await self._get(
            endpoint="/trains-between-stations/",
            query={
                "stnFrom": from_station_code,
                "stnTo": to_station_code,
                "date": date,
            },
        )

    async def station_info(self, station_name: str) -> dict[str, Any]:
        return await self._get(
            endpoint="/station/",
            query={"stnName": station_name},
        )

    async def _get(self, endpoint: str, query: dict[str, Any]) -> dict[str, Any]:
        if not self.api_key:
            return self._error(
                code="missing_api_key",
                message="ERAIL_API_KEY is not set.",
                hint="Get a key from http://api.erail.in/auth/register and set ERAIL_API_KEY.",
            )

        params = {**query, "key": self.api_key}
        url = f"{self.base_url}{endpoint}"

        try:
            if self._client is not None:
                response = await self._client.get(url, params=params, timeout=self.timeout)
            else:
                async with httpx.AsyncClient() as client:
                    response = await client.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
        except httpx.TimeoutException:
            return self._error(
                code="request_timeout",
                message="The eRail API request timed out.",
                hint="Try again in a moment or reduce the query scope.",
            )
        except httpx.HTTPStatusError as exc:
            return self._error(
                code="bad_status",
                message=f"eRail API returned HTTP {exc.response.status_code}.",
                hint="Check your API key, endpoint access, and input values.",
            )
        except httpx.HTTPError as exc:
            return self._error(
                code="request_failed",
                message=f"eRail API request failed: {exc}",
                hint="Check network access and try again.",
            )

        try:
            data = response.json()
        except ValueError:
            return self._error(
                code="invalid_json",
                message="eRail API returned a non-JSON response.",
                hint="The upstream service may be unavailable or returning an unexpected format.",
            )

        safe_query = dict(query)
        return ToolResponse(
            endpoint=endpoint,
            query=safe_query,
            data=data,
        ).model_dump()

    @staticmethod
    def _error(code: str, message: str, hint: str | None = None) -> dict[str, Any]:
        return ToolError(error=RailIndiaError(code=code, message=message, hint=hint)).model_dump()
