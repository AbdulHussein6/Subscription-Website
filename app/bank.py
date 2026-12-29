from decimal import Decimal
from pathlib import Path

import httpx

TINK = "https://api.tink.com"


def secret(name):
    return Path("/run/secrets", name).read_text().strip()


def fetch_payments(code):
    with httpx.Client(base_url=TINK, timeout=30) as tink:
        answer = tink.post("/api/v1/oauth/token", data={
            "code": code,
            "client_id": secret("tink_client_id"),
            "client_secret": secret("tink_client_secret"),
            "grant_type": "authorization_code",
        })
        answer.raise_for_status()
        ticket = {"Authorization": "Bearer " + answer.json()["access_token"]}

        payments = []
        page = {"pageSize": 100}
        while True:
            answer = tink.get("/data/v2/transactions", params=page, headers=ticket)
            answer.raise_for_status()
            result = answer.json()
            for item in result["transactions"]:
                money = item["amount"]
                value = money["value"]
                amount = Decimal(value["unscaledValue"]).scaleb(-int(value["scale"]))
                if item["status"] == "BOOKED" and money["currencyCode"] == "SEK" and amount < 0:
                    payments.append((item["dates"]["booked"], item["descriptions"]["display"], -amount))
            if not result.get("nextPageToken"):
                return payments
            page["pageToken"] = result["nextPageToken"]
