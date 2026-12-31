from datetime import date

from generate import week_label


def test_same_month():
    assert week_label(
        date(2027, 1, 8),
        date(2027, 1, 17)
    ) == ("JAN 8–17", "2027")


def test_cross_month():
    assert week_label(
        date(2027, 1, 29),
        date(2027, 2, 7)
    ) == ("JAN 29–FEB 7", "2027")


def test_cross_year():
    assert week_label(
        date(2026, 12, 31),
        date(2027, 1, 10)
    ) == ("DEC 31–JAN 10", "2026–2027")