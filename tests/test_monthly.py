
from datetime import date

import pandas as pd
import pytest

from generate import resolve_month


@pytest.mark.parametrize(
    "month, expected_start, expected_end",
    [
        ("2026-12", "2026-12-01", "2026-12-31"),
        ("2027-01", "2027-01-01", "2027-01-31"),
        ("2027-02", "2027-02-01", "2027-02-28"),
        ("2028-02", "2028-02-01", "2028-02-29"),
        ("2027-04", "2027-04-01", "2027-04-30"),
        ("2027-07", "2027-07-01", "2027-07-31"),
    ],
)
def test_resolve_explicit_month(
    month,
    expected_start,
    expected_end,
):
    start, end = resolve_month(month)

    assert start == pd.Timestamp(expected_start)
    assert end == pd.Timestamp(expected_end)


@pytest.mark.parametrize(
    "today, expected_start, expected_end",
    [
        (
            date(2026, 11, 29),
            "2026-12-01",
            "2026-12-31",
        ),
        (
            date(2026, 12, 31),
            "2027-01-01",
            "2027-01-31",
        ),
        (
            date(2027, 1, 15),
            "2027-02-01",
            "2027-02-28",
        ),
        (
            date(2028, 1, 31),
            "2028-02-01",
            "2028-02-29",
        ),
    ],
)
def test_resolve_next_month(
    today,
    expected_start,
    expected_end,
):
    start, end = resolve_month(today=today)

    assert start == pd.Timestamp(expected_start)
    assert end == pd.Timestamp(expected_end)


@pytest.mark.parametrize(
    "invalid_month",
    [
        "",
        "December",
        "2026-13",
        "2026-00",
        "2026-2",
        "26-12",
        "2026-12-01",
        "2026/12",
    ],
)
def test_resolve_invalid_month(invalid_month):
    with pytest.raises(ValueError):
        resolve_month(invalid_month)


def test_explicit_month_overrides_today():
    start, end = resolve_month(
        "2027-06",
        today=date(2026, 11, 29),
    )

    assert start == pd.Timestamp("2027-06-01")
    assert end == pd.Timestamp("2027-06-30")
