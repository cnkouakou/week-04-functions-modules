import string
from datetime import date

import pytest

from utils import age_on, days_until, generate_password

ALLOWED = set(string.ascii_letters + string.digits + string.punctuation)


def test_password_default_length():
    assert len(generate_password()) == 12


def test_password_custom_lengths():
    assert len(generate_password(20)) == 20
    assert len(generate_password(1)) == 1


def test_password_uses_only_allowed_characters():
    pw = generate_password(200)
    assert set(pw) <= ALLOWED


def test_password_is_a_string():
    assert isinstance(generate_password(), str)


def test_age_on_birthday():
    assert age_on(date(1990, 6, 15), date(2026, 6, 15)) == 36


def test_age_day_before_birthday():
    assert age_on(date(1990, 6, 15), date(2026, 6, 14)) == 35


def test_age_first_year_of_life():
    assert age_on(date(2026, 1, 1), date(2026, 1, 1)) == 0
    assert age_on(date(2026, 1, 1), date(2026, 12, 31)) == 0
    assert age_on(date(2026, 1, 1), date(2027, 1, 1)) == 1


def test_age_leap_day_birthday():
    # Born 29 Feb 2000: by the month/day comparison, the birthday has
    # not happened yet on 28 Feb, and has by 1 Mar.
    assert age_on(date(2000, 2, 29), date(2026, 2, 28)) == 25
    assert age_on(date(2000, 2, 29), date(2026, 3, 1)) == 26


def test_age_on_before_birth_raises():
    with pytest.raises(ValueError):
        age_on(date(2000, 1, 1), date(1999, 12, 31))


def test_days_until_future():
    assert days_until(date(2026, 12, 25), date(2026, 12, 20)) == 5


def test_days_until_same_day():
    assert days_until(date(2026, 12, 20), date(2026, 12, 20)) == 0


def test_days_until_past_is_negative():
    assert days_until(date(2026, 12, 20), date(2026, 12, 25)) == -5
