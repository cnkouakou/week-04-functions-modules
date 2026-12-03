"""Week 4 utilities: a password generator and date helpers.

Complete the functions below. Each stub raises NotImplementedError
until you implement it.
"""

import random
import string
from datetime import date  # noqa: F401  (handy for trying things in the REPL)


def generate_password(length=12):
    """Return a random password of the given length.

    The password is built from ASCII letters, digits and punctuation
    (``string.ascii_letters + string.digits + string.punctuation``),
    chosen at random.

    Example:
        >>> pw = generate_password()
        >>> len(pw)
        12
        >>> len(generate_password(20))
        20
    """
    raise NotImplementedError


def age_on(birth_date, on_date):
    """Return the age in full years of a person born on ``birth_date``,
    as of ``on_date``. Both arguments are ``datetime.date`` objects.

    Example:
        >>> from datetime import date
        >>> age_on(date(1990, 6, 15), date(2026, 6, 14))
        35
        >>> age_on(date(1990, 6, 15), date(2026, 6, 15))
        36

    Raises ValueError if ``on_date`` is before ``birth_date``.
    """
    raise NotImplementedError


def days_until(target, today):
    """Return the number of days from ``today`` until ``target``.
    Both arguments are ``datetime.date`` objects. The result is
    negative when ``target`` is in the past.

    Example:
        >>> from datetime import date
        >>> days_until(date(2026, 12, 25), date(2026, 12, 20))
        5
        >>> days_until(date(2026, 12, 20), date(2026, 12, 25))
        -5
    """
    raise NotImplementedError
