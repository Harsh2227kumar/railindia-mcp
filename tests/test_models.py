import pytest
from pydantic import ValidationError

from railindia_mcp.models import (
    PnrStatusInput,
    SeatAvailabilityInput,
    StationInfoInput,
    TrainScheduleInput,
    TrainsBetweenStationsInput,
    normalize_date,
    normalize_station_code,
)


def test_train_number_accepts_five_digits() -> None:
    assert TrainScheduleInput(train_number="12301").train_number == "12301"


def test_train_number_rejects_bad_shape() -> None:
    with pytest.raises(ValidationError):
        TrainScheduleInput(train_number="1230A")


def test_pnr_accepts_ten_digits() -> None:
    assert PnrStatusInput(pnr="1234567890").pnr == "1234567890"


def test_pnr_rejects_bad_shape() -> None:
    with pytest.raises(ValidationError):
        PnrStatusInput(pnr="123456789")


def test_station_code_normalizes_uppercase() -> None:
    assert normalize_station_code(" ndls ") == "NDLS"


def test_station_code_rejects_invalid_values() -> None:
    with pytest.raises(ValueError):
        normalize_station_code("N")


def test_date_accepts_dd_mm_yyyy() -> None:
    assert normalize_date("25-06-2026") == "25-06-2026"


def test_date_rejects_other_formats() -> None:
    with pytest.raises(ValueError):
        normalize_date("2026-06-25")


def test_seat_availability_normalizes_inputs() -> None:
    payload = SeatAvailabilityInput(
        train_number="12301",
        from_station_code="ndls",
        to_station_code="hwh",
        date="25-06-2026",
        travel_class="3A",
    )
    assert payload.from_station_code == "NDLS"
    assert payload.to_station_code == "HWH"
    assert payload.travel_class.value == "3A"


def test_seat_availability_rejects_unknown_class() -> None:
    with pytest.raises(ValidationError):
        SeatAvailabilityInput(
            train_number="12301",
            from_station_code="NDLS",
            to_station_code="HWH",
            date="25-06-2026",
            travel_class="XX",
        )


def test_trains_between_stations_input() -> None:
    payload = TrainsBetweenStationsInput(
        from_station_code="ngp",
        to_station_code="bct",
        date="25-06-2026",
    )
    assert payload.from_station_code == "NGP"
    assert payload.to_station_code == "BCT"


def test_station_info_normalizes_whitespace() -> None:
    assert StationInfoInput(station_name=" new   delhi ").station_name == "new delhi"
