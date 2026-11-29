
from datetime import date

import pandas as pd
import pytest
from generate import (
    resolve_month,
    get_month_weeks,
    get_monthly_stats,
    build_month_calendar,
    prep_monthly_shows,
)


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



def test_get_month_weeks_december():
    start, end = resolve_month("2026-12")

    weeks = get_month_weeks(start, end)

    actual = [
        (w["start"].day, w["end"].day)
        for w in weeks
    ]

    assert actual == [
        (1, 6),
        (7, 13),
        (14, 20),
        (21, 27),
        (28, 31),
    ]

    assert [w["week_number"] for w in weeks] == [
        1, 2, 3, 4, 5
    ]


@pytest.mark.parametrize(
    "month, expected_weeks",
    [
        ("2027-02", 4),
        ("2026-12", 5),
        ("2026-08", 6),
        ("2028-02", 5),
    ],
)
def test_month_week_count(month, expected_weeks):
    start, end = resolve_month(month)

    weeks = get_month_weeks(start, end)

    assert len(weeks) == expected_weeks
    assert weeks[0]["start"] == start
    assert weeks[-1]["end"] == end

    for previous, current in zip(weeks, weeks[1:]):
        assert (
            previous["end"] + pd.Timedelta(days=1)
            == current["start"]
        )


@pytest.fixture
def sample_monthly_shows():
    return pd.DataFrame(
        [
            {
                "date": "2026-12-04",
                "venue": "89th Street",
                "bands": "Band A|Band B",
                "include": True,
                "Notations": "SHARKBITE",
            },
            {
                "date": "2026-12-04",
                "venue": "Blue Note",
                "bands": "Band C",
                "include": True,
            },
            {
                "date": "2026-12-19",
                "venue": "89TH STREET",
                "bands": "Band D",
                "include": True,
            },
            {
                "date": "2026-12-20",
                "venue": "Sanctuary",
                "bands": "Excluded Band",
                "include": False,
            },
            {
                "date": "2026-11-30",
                "venue": "Blue Note",
                "bands": "November Band",
                "include": True,
            },
            {
                "date": "2027-01-01",
                "venue": "Blue Note",
                "bands": "January Band",
                "include": True,
            },
            {
                "date": "invalid",
                "venue": "Blue Note",
                "bands": "Invalid Date Band",
                "include": True,
            },
        ]
    )


def test_monthly_stats(sample_monthly_shows):
    start, end = resolve_month("2026-12")

    result = prep_monthly_shows(
        sample_monthly_shows, start, end
    )

    assert result["stats"] == {
        "show_count": 3,
        "venue_count": 2,
        "show_days": 2,
        "daily_counts": {4: 2, 19: 1},
    }


def test_monthly_stats_empty():
    assert get_monthly_stats(pd.DataFrame()) == {
        "show_count": 0,
        "venue_count": 0,
        "show_days": 0,
        "daily_counts": {},
    }


def test_build_month_calendar():
    start, _ = resolve_month("2026-12")

    grid = build_month_calendar(
        start,
        {4: 2, 19: 1},
    )

    assert len(grid) == 5
    assert all(len(week) == 7 for week in grid)

    assert grid[0][0] == {
        "day": None,
        "show_count": 0,
    }

    assert grid[0][4] == {
        "day": 4,
        "show_count": 2,
    }

    assert grid[2][5] == {
        "day": 19,
        "show_count": 1,
    }

    assert grid[-1][3]["day"] == 31


def test_monthly_week_grouping(sample_monthly_shows):
    start, end = resolve_month("2026-12")

    result = prep_monthly_shows(
        sample_monthly_shows, start, end
    )

    assert result["month"] == "DECEMBER"
    assert result["year"] == 2026

    weeks = result["weeks"]

    assert len(weeks) == 2

    assert [w["week_number"] for w in weeks] == [1, 3]
    assert [w["show_count"] for w in weeks] == [2, 1]

    assert len(weeks[0]["groups"]) == 1
    assert len(weeks[0]["groups"][0]["events"]) == 2

    event = weeks[0]["groups"][0]["events"][0]

    assert event["bands_display"] == "Band A • Band B"
    assert event["notation"] == "SHARKBITE"


def test_monthly_empty():
    start, end = resolve_month("2026-12")

    result = prep_monthly_shows(
        pd.DataFrame(), start, end
    )

    assert result["weeks"] == []
    assert result["stats"]["show_count"] == 0
    assert len(result["calendar"]) == 5

    assert all(
        cell["show_count"] == 0
        for week in result["calendar"]
        for cell in week
    )


def test_monthly_counts_consistent(sample_monthly_shows):
    start, end = resolve_month("2026-12")

    result = prep_monthly_shows(
        sample_monthly_shows, start, end
    )

    calendar_total = sum(
        cell["show_count"]
        for week in result["calendar"]
        for cell in week
    )

    weekly_total = sum(
        week["show_count"]
        for week in result["weeks"]
    )

    assert (
        calendar_total
        == weekly_total
        == result["stats"]["show_count"]
    )
