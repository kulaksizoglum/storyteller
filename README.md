# Storyteller

AI-powered interactive story app. Pick a theme, get a story segment + 2 choices, and shape the narrative as you go.

**Stack:** React + JavaScript (Vite) · FastAPI · PostgreSQL · SQLAlchemy · Alembic · OpenAI (with mock fallback)

```
storyteller/
├── backend/      # FastAPI + SQLAlchemy + Alembic
└── frontend/     # React + JS + Vite
```

## 1. PostgreSQL

Install PostgreSQL 14+ locally (e.g. with Postgres.app on macOS, the official installer on Windows, or `apt install postgresql` on Linux). Then create the database and user:

```bash
psql -U postgres
```

```sql
CREATE USER storyteller WITH PASSWORD 'storyteller';
CREATE DATABASE storyteller OWNER storyteller;
GRANT ALL PRIVILEGES ON DATABASE storyteller TO storyteller;
\q
```

If you already have your own Postgres credentials, just update `DATABASE_URL` in `backend/.env`.

## 2. Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env — add your OPENAI_API_KEY (optional; mock used if missing)
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```

API: <http"://localhost:8000> · Docs: <http://localhost:8000/docs>

## 3. Frontend

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

App: <http://localhost:5173>

## AI configuration

Set `OPENAI_API_KEY` in `backend/.env`. Without it, `app/ai_service.py` falls back to a built-in mock generator so the app still works end-to-end.

You can swap providers in **`backend/app/ai_service.py`** — that's the single integration point. Look for the `# >>> ADD YOUR AI PROVIDER HERE` marker.

## API

| Method | Path                     | Body                              | Returns                |
| ------ | ------------------------ | --------------------------------- | ---------------------- |
| POST   | `/stories`               | `{ theme }`                       | new story + first step |
| GET    | `/stories`               | —                                 | list of stories        |
| GET    | `/stories/{id}`          | —                                 | story + all steps      |
| POST   | `/stories/{id}/continue` | `{ selected_choice: "a" \| "b" }` | next step              |

## Notes

- CORS is open to `http://localhost:5173` by default — edit `BACKEND_CORS_ORIGINS` in `backend/.env`.
- Migrations live in `backend/alembic/versions/`.
- Schema is intentionally small — extend `models.py` + add a new Alembic revision.
