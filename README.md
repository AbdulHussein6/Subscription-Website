# Subscription finder

Finds subscriptions you may have forgotten, by looking for payments that repeat at regular intervals.

![The page in the light, dark, forest and sunset themes](docs/themes.png)

*The four themes, shown with made-up payments.*

> **This is a learning project.** Use it only with Tink's Demo Bank. It has no login yet, so never connect a real bank account.

## How it is built

```mermaid
flowchart LR
    you["You<br>Browser"] --> web
    subgraph docker["Docker on my computer"]
        web["Web app<br>Python"] --> db["Database<br>PostgreSQL"]
        db --> volume[("Volume<br>Keeps the data")]
    end
    web --> tink["Tink<br>Demo Bank"]
```

Only the web app can be opened from the browser. The database has no open port.

## What happens when you connect a bank

```mermaid
sequenceDiagram
    participant You
    participant App as Web app
    participant Tink
    participant DB as Database
    You->>App: Click "Connect bank"
    App->>Tink: Send you to Tink
    You->>Tink: Log in to Demo Bank
    Tink->>App: Send you back with a one-time code
    App->>Tink: Swap the code for the payments
    App->>DB: Save the payments
    App->>You: Show the subscriptions it found
```

The app never sees the bank login. Tink handles it.

## What happens when I upload code

```mermaid
flowchart LR
    push["git push"] --> github["GitHub"]
    github --> test["Test the detective"]
    test -->|Passed| build["Build the container"]
    test -->|Failed| stop["Stop and show the error"]
    build --> done["Check mark"]
```

## Tools

| Tool | What I use it for |
|---|---|
| Docker | Runs the app and the database in containers |
| Docker Compose | Starts both with one command |
| PostgreSQL | The database |
| Python and FastAPI | The web app |
| HTML, CSS and JavaScript | The page, the colours and the themes |
| Tink | Test bank and payments |
| Git and GitHub | Save every version of the code |
| GitHub Actions | Tests the code after every upload |
| pytest | Runs the tests |
| VS Code | Editing the files |

## First-time setup (Windows PowerShell)

You need Docker Desktop and a Tink Console account with a sandbox app. Add this redirect URI to the Tink app: `http://localhost:8000/callback`

Create the folder and two random passwords:

```powershell
mkdir secrets
[guid]::NewGuid().ToString("N") | Set-Content -NoNewline -Encoding ascii secrets/db_password.txt
[guid]::NewGuid().ToString("N") | Set-Content -NoNewline -Encoding ascii secrets/app_password.txt
```

Paste the keys from Tink Console into these files:

```powershell
notepad secrets/tink_client_id.txt
notepad secrets/tink_client_secret.txt
```

## Start

```powershell
docker compose up -d --build
```

Wait 10 seconds and open http://localhost:8000

## Useful commands

| I want to | Command |
|---|---|
| See what is running | `docker compose ps -a` |
| See errors | `docker compose logs web --tail 30` |
| Stop and keep the data | `docker compose down` |
| Delete all the data | `docker compose down -v` |
| Get changes from GitHub | `git pull` |
| Upload my changes | `git add .`, then `git commit -m "Message"`, then `git push` |

Files in the `db` folder only run when the database is empty. After changing them, delete the data and start again.

## Files

| File | What it does |
|---|---|
| `docker-compose.yml` | Which containers to run |
| `app/main.py` | The web page |
| `app/bank.py` | Fetches payments from Tink |
| `app/finder.py` | Finds the subscriptions |
| `app/static/` | Colours and themes |
| `app/Dockerfile` | How the app container is built |
| `db/` | Creates the tables and the app's database login |
| `docs/` | Pictures for this page |
| `tests/` | Checks that the detective works |
| `.github/workflows/check.yml` | The pipeline |
| `secrets/` | Passwords and keys, only on my computer |

## What I have learned

- A container can be thrown away. The data lives in a volume.
- An app should only get the rights it needs.
- Passwords belong in their own files, never in the code.
- Tests catch mistakes before the users do.
- `git revert` undoes a mistake without losing the history.

## Problems I solved

| Problem | Reason |
|---|---|
| The page did not open | The web container had stopped. The logs showed why |
| A change did nothing | The build failed, so Docker kept the old version |
| A key was not found | The file name had `-` instead of `_` |
| Git could not find `main` | My branch is called `master` |

## Known limits

- Only reads finished payments in SEK
- Shop names must be written the same way every time
- Connecting a bank replaces the earlier payments
- Everyone who can open the page sees the same payments

## Next steps

- [ ] Add a login
- [ ] Recognise shop names that are written differently
- [ ] Put the app in the cloud
- [ ] Deploy automatically from the pipeline
