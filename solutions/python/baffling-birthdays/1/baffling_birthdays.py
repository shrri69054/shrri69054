from datetime import date, timedelta
from random import choice, randrange

NON_LEAP_YEARS = [
    year for year in range(1900, 2026)
    if year % 4 != 0 or year == 1900
]


def shared_birthday(birthdates):
    # str() handles date objects and "YYYY-MM-DD" strings; [5:] is "MM-DD"
    birthdays = [str(birthdate)[5:] for birthdate in birthdates]
    return len(set(birthdays)) < len(birthdays)


def random_birthdates(number):
    return [
        date(choice(NON_LEAP_YEARS), 1, 1) + timedelta(days=randrange(365))
        for _ in range(number)
    ]


def estimated_probability_of_shared_birthday(number):
    no_match = 1.0

    for people in range(number):
        no_match *= max(365 - people, 0) / 365

    return (1 - no_match) * 100