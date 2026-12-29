from datetime import date

from finder import find_subscriptions


def test_finds_a_monthly_subscription():
    payments = [
        (date(2026, 10, 15), "Netflix", 149),
        (date(2026, 11, 15), "Netflix", 149),
        (date(2026, 12, 15), "Netflix", 149),
    ]
    assert find_subscriptions(payments) == [("Netflix", 149, "monthly", date(2026, 12, 15))]


def test_ignores_food_shopping():
    payments = [
        (date(2026, 12, 1), "Food Store", 412),
        (date(2026, 12, 8), "Food Store", 87),
        (date(2026, 12, 15), "Food Store", 655),
    ]
    assert find_subscriptions(payments) == []
