# Spotify Artist Metadata App

Full-stack MVP for exploring public Spotify artist metadata. Originally started as a micro-genre explorer, but has since evolved as third-party APIs changed. The backend uses FastAPI and keeps Spotify credentials server-side. The frontend uses React + Vite and talks only to the local backend API.

> **Note:** Spotify has removed genre metadata from its public API. The application architecture, authentication flow, and data pipeline remain fully functional, but genre information is no longer returned by Spotify.


## Spotify API Credentials

Spotify API keys are needed to return artist data. If Spotify API keys are available:

1. Duplicate `.env.example` and rename the copy to `.env`.
2. Add your Spotify API credentials.

Spotify credentials belong only on the backend.

Artist data is returned with valid API keys:

![alt text](image.png)

Without valid API keys, a 400 response is returned:

![alt text](image-3.png)


## Future Improvements

- Integrate additional music metadata providers to restore and expand genre discovery.
- Containerize the application with Docker.
- Deploy a live demo

## Project Architecture

### Frontend
- React
- Vite

### Backend
- FastAPI
- Python

### External APIs
- Spotify Web API

## Project Structure

```text
spotify_app/
  backend/
    app/
      main.py
      config.py
      models/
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

### macOS/Linux

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

### Windows

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python -m uvicorn app.main:app --reload --port 8000
```

The backend health endpoint should respond at:

```text
http://127.0.0.1:8000/health
```

Artist search is available at:

```text
http://127.0.0.1:8000/spotify/artist/Radiohead
```

## Frontend Setup

In a second terminal:

### macOS/Linux

```bash
cd frontend
npm install
[ -f .env ] || cp .env.example .env
npm run dev
```

### Windows

```powershell
cd frontend
npm install
if (!(Test-Path .env)) { Copy-Item .env.example .env }
npm run dev
```

Open the Vite URL shown in the terminal, usually:

```text
http://localhost:5173
```

