from html import escape
from urllib.parse import urlencode

import httpx
import psycopg
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from bank import fetch_payments, secret
from finder import find_subscriptions

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"))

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


def kronor(amount):
    return f"{amount:,.0f} kr".replace(",", " ")


def page(title, content):
    return HTMLResponse(f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link rel="stylesheet" href="/static/style.css">
  <script src="/static/theme.js"></script>
</head>
<body>
  <main>
    <header>
      <h1>{title}</h1>
      <label>Theme
        <select id="theme">
          <option value="light">Light</option>
          <option value="dark">Dark</option>
          <option value="forest">Forest</option>
          <option value="sunset">Sunset</option>
        </select>
      </label>
    </header>
    {content}
  </main>
</body>
</html>""")


@app.get("/")
def home():
    payments = get_payments()
    found = find_subscriptions(payments)
    rows = ""
    total = 0
    for shop, price, rhythm, last_paid in found:
        per_year = price * PAYMENTS_PER_YEAR[rhythm]
        total += per_year
        rows += f"""
        <tr>
          <td class="name">{escape(shop)}</td>
          <td>{rhythm.capitalize()}</td>
          <td class="soft">{last_paid}</td>
          <td class="number">{kronor(price)}</td>
          <td class="number name">{kronor(per_year)}</td>
        </tr>"""
    if not rows:
        rows = '<tr><td colspan="5">No subscriptions found yet.</td></tr>'
    return page("My subscriptions", f"""
    <section class="total">
      <p>You pay per year</p>
      <p class="big">{kronor(total)}</p>
      <p>That is {kronor(total / 12)} per month for {len(found)} subscriptions</p>
    </section>
    <section class="card">
      <table>
        <tr>
          <th>Name</th><th>How often</th><th>Last paid</th>
          <th class="number">Price</th><th class="number">Per year</th>
        </tr>{rows}
      </table>
    </section>
    <p class="soft">Found by looking through {len(payments)} payments.</p>
    <p><a class="button" href="{escape(tink_link())}">Connect bank</a></p>
    """)


@app.get("/callback")
def callback(code: str = ""):
    if not code:
        return page("The bank was not connected", '<p><a class="button" href="/">Try again</a></p>')
    try:
        payments = fetch_payments(code)
    except httpx.HTTPStatusError as error:
        number = error.response.status_code
        return page(f"Tink said no (error {number})", '<p><a class="button" href="/">Try again</a></p>')
    save_payments(payments)
    return RedirectResponse("/", status_code=303)
