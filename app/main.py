from html import escape
from urllib.parse import urlencode

import httpx
import psycopg
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, RedirectResponse

from bank import fetch_payments, secret
from finder import find_subscriptions

app = FastAPI()

PAYMENTS_PER_YEAR = {"weekly": 52, "monthly": 12, "yearly": 1}


def open_database():
    return psycopg.connect(host="db", dbname="subscriptions", user="app", password=secret("app_password"))


def get_payments():
    with open_database() as db:
        return db.execute("SELECT paid_on, shop, amount FROM payments").fetchall()


def save_payments(payments):
    with open_database() as db:
        db.execute("DELETE FROM payments")
        db.cursor().executemany(
            "INSERT INTO payments (paid_on, shop, amount) VALUES (%s, %s, %s)", payments
        )


def tink_link():
    settings = {
        "client_id": secret("tink_client_id"),
        "redirect_uri": "http://localhost:8000/callback",
        "market": "SE",
        "locale": "en_US",
        "test": "true",
    }
    return "https://link.tink.com/1.0/transactions/connect-accounts?" + urlencode(settings)


@app.get("/", response_class=HTMLResponse)
def home():
    payments = get_payments()
    rows = ""
    total = 0
    for shop, price, rhythm, last_paid in find_subscriptions(payments):
        per_year = price * PAYMENTS_PER_YEAR[rhythm]
        total += per_year
        rows += f"<tr><td>{escape(shop)}</td><td>{price} SEK</td><td>{rhythm}</td><td>{last_paid}</td><td>{per_year} SEK</td></tr>"
    return f"""
    <h1>Subscriptions I found</h1>
    <p><a href="{escape(tink_link())}">Connect bank</a></p>
    <p>I looked through {len(payments)} payments.</p>
    <table border="1" cellpadding="8">
      <tr><th>Name</th><th>Price</th><th>How often</th><th>Last paid</th><th>Per year</th></tr>
      {rows}
    </table>
    <p><b>Total per year: {total} SEK</b></p>
    """


@app.get("/callback")
def callback(code: str = ""):
    if not code:
        return HTMLResponse("<h1>The bank was not connected</h1><p><a href='/'>Try again</a></p>")
    try:
        payments = fetch_payments(code)
    except httpx.HTTPStatusError as error:
        number = error.response.status_code
        return HTMLResponse(f"<h1>Tink said no (error {number})</h1><p><a href='/'>Try again</a></p>")
    save_payments(payments)
    return RedirectResponse("/", status_code=303)
