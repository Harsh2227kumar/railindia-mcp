from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator


DATE_FORMAT = "%d-%m-%Y"


class TravelClass(StrEnum):
    SL = "SL"
    THIRD_AC = "3A"
    SECOND_AC = "2A"
    FIRST_AC = "1A"
    CHAIR_CAR = "CC"


class RailIndiaError(BaseModel):
    code: str
    message: str
    hint: str | None = None


class ToolError(BaseModel):
    error: RailIndiaError


class ToolResponse(BaseModel):
    ok: bool = True
    source: str = "erail"
    endpoint: str
    query: dict[str, Any]
    data: Any


class TrainScheduleInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    train_number: str = Field(..., description="5-digit Indian Railways train number")

    @field_validator("train_number")
    @classmethod
    def validate_train_number(cls, value: str) -> str:
        return normalize_train_number(value)


class PnrStatusInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    pnr: str = Field(..., description="10-digit PNR number")

    @field_validator("pnr")
    @classmethod
    def validate_pnr(cls, value: str) -> str:
        return normalize_pnr(value)


class SeatAvailabilityInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    train_number: str
    from_station_code: str
    to_station_code: str
    date: str
    travel_class: TravelClass = TravelClass.SL

    @field_validator("train_number")
    @classmethod
    def validate_train_number(cls, value: str) -> str:
        return normalize_train_number(value)

    @field_validator("from_station_code", "to_station_code")
    @classmethod
    def validate_station_code(cls, value: str) -> str:
        return normalize_station_code(value)

    @field_validator("date")
    @classmethod
    def validate_date(cls, value: str) -> str:
        return normalize_date(value)


class TrainsBetweenStationsInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    from_station_code: str
    to_station_code: str
    date: str

    @field_validator("from_station_code", "to_station_code")
    @classmethod
    def validate_station_code(cls, value: str) -> str:
        return normalize_station_code(value)

    @field_validator("date")
    @classmethod
    def validate_date(cls, value: str) -> str:
        return normalize_date(value)


class StationInfoInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    station_name: str = Field(..., min_length=2, max_length=80)

    @field_validator("station_name")
    @classmethod
    def validate_station_name(cls, value: str) -> str:
        normalized = " ".join(value.strip().split())
        if len(normalized) < 2:
            raise ValueError("station name must contain at least 2 characters")
        return normalized


def normalize_train_number(value: str) -> str:
    normalized = value.strip()
    if not normalized.isdigit() or len(normalized) != 5:
        raise ValueError("train number must be exactly 5 digits")
    return normalized


def normalize_pnr(value: str) -> str:
    normalized = value.strip()
    if not normalized.isdigit() or len(normalized) != 10:
        raise ValueError("PNR must be exactly 10 digits")
    return normalized


def normalize_station_code(value: str) -> str:
    normalized = value.strip().upper()
    if not normalized.isalnum() or not 2 <= len(normalized) <= 5:
        raise ValueError("station code must be 2-5 letters or digits")
    return normalized


def normalize_date(value: str) -> str:
    normalized = value.strip()
    try:
        parsed = datetime.strptime(normalized, DATE_FORMAT)
    except ValueError as exc:
        raise ValueError("date must use DD-MM-YYYY format") from exc
    return parsed.strftime(DATE_FORMAT)


def validation_error(exc: Exception) -> dict[str, Any]:
    return ToolError(
        error=RailIndiaError(
            code="invalid_input",
            message=str(exc),
            hint="Check the tool argument descriptions and try again.",
        )
    ).model_dump()
