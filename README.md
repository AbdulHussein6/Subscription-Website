# Subscription finder

Classification: Internal

Finds subscriptions you may have forgotten, by looking for payments
that repeat at regular intervals.

This is a learning project. Use it only with Tink's Demo Bank.
It has no login, so never connect a real bank account.

## How it works

1. You click "Connect bank" and log in to Demo Bank at Tink.
2. The app fetches the payments and saves them in the database.
3. It looks for the same shop, a similar price and a regular rhythm.
4. The page shows what it found and the cost per year.

## What you need

- Docker Desktop
- A Tink Console account with a sandbox app
- This redirect URI added to the Tink app:
  http://localhost:8000/callback

## First-time setup (Windows PowerShell)

Create the folder and two random passwords:

    mkdir secrets
    [guid]::NewGuid().ToString("N") | Set-Content -NoNewline -Encoding ascii secrets/db_password.txt
    [guid]::NewGuid().ToString("N") | Set-Content -NoNewline -Encoding ascii secrets/app_password.txt

Paste the keys from Tink Console into these files:

    notepad secrets/tink_client_id.txt
    notepad secrets/tink_client_secret.txt

## Start

    docker compose up -d --build

Wait 10 seconds and open http://localhost:8000

## Useful commands

- See what is running:  docker compose ps -a
- See errors:           docker compose logs web --tail 30
- Stop, keep the data:  docker compose down
- Delete all the data:  docker compose down -v

Files in the db folder only run when the database is empty.
After changing them, delete the data and start again.

## Files

- docker-compose.yml: which containers to run
- app/main.py:        the web page
- app/bank.py:        fetches payments from Tink
- app/finder.py:      finds the subscriptions
- app/Dockerfile:     how the app container is built
- db/:                creates the tables and the app's database login
- secrets/:           passwords and keys, never saved in Git

## Known limits

- Only finds weekly, monthly and yearly payments
- Only reads finished payments in SEK
- Shop names must be written the same way every time
- Connecting a bank replaces the earlier payments
Testing the pipeline
