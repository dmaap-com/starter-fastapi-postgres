# FastAPI and Postgres starter for Dmaap

A Python API built with [FastAPI](https://fastapi.tiangolo.com) that keeps its data in a Postgres database, with a migration, a health check and interactive API documentation at `/docs`. Ready to run on [Dmaap](https://dmaap.com).

[![Deploy on Dmaap](https://app.dmaap.com/button.svg)](https://app.dmaap.com/new?repo=https://github.com/dmaap-com/starter-fastapi-postgres)

## Deploy it

**With the button above.** It deploys this repository into your own Dmaap account, **with a Postgres database**: Dmaap creates the database, connects it to the app, runs the migration and starts the API. Sign in (or sign up) with your e-mail address, check what will be created, and click *Deploy*.

**From your AI coding tool.** Clone this repository, open the folder in Claude Code, Codex, Cursor or VS Code, and paste:

```text
Read https://app.dmaap.com/docs/deploy-with-ai.md and deploy this project on dmaap.com
```

It asks for your e-mail address and the code Dmaap mails you, and puts the app online without leaving the chat. Nothing to install.

**As your own copy.** Click *Use this template* on GitHub, change it, and deploy your copy with the button (change the address after `repo=` in the link to your repository). Or deploy the folder:

```sh
curl -fsSL https://app.dmaap.com/install.sh | sh     # Windows: powershell -c "irm https://app.dmaap.com/install.ps1 | iex"
dmaap login
dmaap db create -p items --kind postgres db
dmaap db attach -p items db -s api
dmaap up -p items -s api
```

## Try it

Open `https://YOUR-ADDRESS/docs` to try every route in the browser, or:

```sh
curl -X POST https://YOUR-ADDRESS/items -H 'Content-Type: application/json' -d '{"name": "first item"}'
curl https://YOUR-ADDRESS/items
```

| Route | What it does |
|---|---|
| `GET /` | Lists the routes |
| `GET /items` | The last 50 items |
| `POST /items` | Adds an item: `{"name": "..."}`, 1 to 200 characters |
| `GET /health` | Answers `ok` once the app and the database work |
| `GET /docs` | Interactive API documentation |

## Run it on your computer

Needs Python 3.10 or newer and a Postgres database.

```sh
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export DATABASE_URL=postgresql://user:password@localhost:5432/items   # PowerShell: $env:DATABASE_URL = "..."
python migrate.py
uvicorn main:app --reload
```

Then open http://localhost:8000/docs.

## What is in it

| File | What it does |
|---|---|
| `main.py` | The API: routes, request checks with Pydantic, the health check |
| `db.py` | The connection pool, from `DATABASE_URL` |
| `migrate.py` | Creates the `items` table. Safe to run again |
| `requirements.txt` | Exact versions of FastAPI, Uvicorn and psycopg |
| `Procfile` | How Dmaap starts it: `uvicorn main:app --host 0.0.0.0 --port $PORT` |
| `dmaap.template.json` | What the Deploy button creates: the database `db` and the service `api`, connected, with the migration before each deploy |
| `platform.json` | The same health check and migration, for deploys from a folder or GitHub |

Dmaap finds `requirements.txt`, installs it, and starts the app with the line in `Procfile`. When a database is attached, it sets `DATABASE_URL` (and `PGHOST`, `PGUSER` and the rest). Inside a Dmaap project the connection does not use TLS, so no SSL settings are needed. Postgres is backed up daily and the last 7 backups are kept. See [Databases](https://app.dmaap.com/docs/databases).

## Next steps

- **Your own domain:** [Custom domains](https://app.dmaap.com/docs/custom-domains).
- **Deploy on every push:** [Deploy from GitHub](https://app.dmaap.com/docs/deploy-github).
- **A background worker or a cron job** from the same code: [Workers and cron jobs](https://app.dmaap.com/docs/workers-and-cron).
- The full guide: [Deploy a FastAPI app with Postgres on Dmaap](https://dmaap.com/guides/deploy-fastapi/).

## License

MIT. FastAPI, Uvicorn and psycopg are under their own licenses.
