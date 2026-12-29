def how_often(dates):
    gaps = [(later - earlier).days for earlier, later in zip(dates, dates[1:])]
    if len(gaps) >= 2 and all(6 <= gap <= 8 for gap in gaps):
        return "weekly"
    if len(gaps) >= 2 and all(27 <= gap <= 33 for gap in gaps):
        return "monthly"
    if len(gaps) >= 1 and all(350 <= gap <= 380 for gap in gaps):
        return "yearly"
    return None


def find_subscriptions(payments):
    shops = {}
    for paid_on, shop, amount in sorted(payments):
        shops.setdefault(shop, []).append((paid_on, amount))

    found = []
    for shop, history in shops.items():
        dates = [paid_on for paid_on, amount in history]
        amounts = [amount for paid_on, amount in history]
        rhythm = how_often(dates)
        similar_price = max(amounts) <= min(amounts) * 5 / 4
        if rhythm and similar_price:
            found.append((shop, amounts[-1], rhythm, dates[-1]))
    return found
