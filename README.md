# Spotify Genre Metadata App

Full-stack MVP for exploring Spotify genre metadata. Phase 1 sets up the local FastAPI backend, React + Vite frontend, environment variables, and a frontend-to-backend health check.

## Project Structure

```text
spotify_app/
  backend/
    app/
      main.py
      config.py
      routes/
      services/
    requirements.txt
    .env.example
  frontend/
    src/
    public/
    package.json
    .env.example
```

## Backend Setup

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

The backend health endpoint should respond at:

```text
http://127.0.0.1:8000/health
```

## Frontend Setup

In a second terminal:

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Open the Vite URL shown in the terminal, usually:

```text
http://localhost:5173
```

## Environment Variables

Backend variables live in `backend/.env`. Spotify credentials belong only on the backend.

Frontend variables live in `frontend/.env`. The frontend should only know the backend API URL, not Spotify credentials.

## Next Spotify Integration Steps

1. Create a backend Spotify auth service using client credentials.
2. Add backend-only Spotify search endpoints.
3. Normalize Spotify responses before returning data to React.
4. Add loading, error, and empty states in the frontend search UI.

