# Spotify Genre Metadata App — AI Project Specification

## Project Overview

Build a full-stack web application that allows users to search for musical artists and retrieve genre metadata using the Spotify Web API.

The application should:

* Search for artists by name
* Retrieve genre metadata
* Display artist information
* Provide a clean frontend UI
* Use a secure backend architecture
* Be structured for future scalability and deployment

This is an MVP-focused project intended to grow into a larger music discovery and genre analysis platform.

---

# Core Functional Requirements

## MVP Features

### Artist Search

Users can:

* Enter an artist name
* Submit a search request
* Receive artist metadata

### Metadata Returned

For each artist, display:

* Artist name
* Genres
* Popularity score
* Spotify URL
* Artist image (if available)

### API Integration

Use Spotify Web API:

* Client Credentials authentication flow
* Search endpoint
* Artist metadata endpoint

---

# Technical Architecture

## Architecture Pattern

Frontend should NEVER communicate directly with Spotify.

Required flow:

Frontend (React)
↓
Backend API (FastAPI)
↓
Spotify Web API

This protects credentials and enables:

* Caching
* Rate limiting
* Analytics
* Future authentication
* Secure secret management

---

# Preferred Tech Stack

## Backend

Language:

* Python 3.11+

Framework:

* FastAPI

Libraries:

* requests OR httpx
* python-dotenv
* uvicorn
* pydantic

Optional Later:

* SQLAlchemy
* Redis
* Celery

---

## Frontend

Framework:

* React

Build Tool:

* Vite

Language:

* JavaScript initially
* TypeScript optional later

Optional UI Libraries:

* Tailwind CSS
* shadcn/ui

---

## Development Tools

Recommended:

* VSCode
* Git
* GitHub
* Postman or Thunder Client

---

# Required Project Structure

spotify-genre-app/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── routes/
│   │   │   └── spotify.py
│   │   ├── services/
│   │   │   └── spotify_service.py
│   │   ├── models/
│   │   └── utils/
│   │
│   ├── requirements.txt
│   ├── .env
│   └── venv/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
├── README.md
└── docker-compose.yml

---

# Backend Requirements

## Environment Variables

Backend must use:

* .env
* python-dotenv

Required environment variables:

* SPOTIFY_CLIENT_ID
* SPOTIFY_CLIENT_SECRET

Never hardcode secrets.

---

## FastAPI Requirements

Backend should:

* Use modular routing
* Separate services from routes
* Include Swagger docs
* Support future async expansion

Required endpoints:

GET /

* Health check endpoint

GET /spotify/artist/{artist_name}

* Returns artist metadata

---

## Spotify Service Requirements

Implement:

* OAuth token retrieval
* Access token management
* Artist search logic
* Error handling

Spotify token flow:

* Client Credentials Flow

---

## Error Handling

Backend must handle:

* Invalid artist names
* Spotify API failures
* Expired tokens
* Missing metadata
* Rate limiting responses

Return structured JSON errors.

Example:
{
"error": "Artist not found"
}

---

# Frontend Requirements

## UI Requirements

Initial UI should include:

* Search input
* Search button
* Results display section

Display:

* Artist name
* Genres
* Popularity
* Artist image
* Spotify profile link

---

## Frontend Architecture

Use:

* Functional React components
* Hooks
* Fetch API or Axios

Recommended folders:

* components
* services
* pages

---

## API Communication

Frontend communicates ONLY with backend.

Never expose Spotify credentials in frontend code.

---

# Initial Backend Example

Expected endpoint behavior:

GET /spotify/artist/radiohead

Returns:

{
"artist_name": "Radiohead",
"genres": [
"alternative rock",
"art rock"
],
"popularity": 84,
"spotify_url": "https://open.spotify.com/artist/..."
}

---

# Development Priorities

## Phase 1 — Foundation

* Initialize backend
* Initialize frontend
* Establish frontend/backend communication
* Configure environment variables

## Phase 2 — Spotify Integration

* Add Spotify authentication
* Add artist search endpoint
* Display results in UI

## Phase 3 — UX Improvements

* Loading states
* Error states
* Better styling
* Mobile responsiveness

## Phase 4 — Data Features

* Search history
* Genre clustering
* Related artists
* Recommendations

## Phase 5 — Infrastructure

* Docker support
* CI/CD
* Deployment
* Database integration

---

# Security Requirements

Must:

* Store secrets in .env
* Ignore secrets via .gitignore
* Prevent credential exposure
* Validate user input
* Handle API failures safely

Should:

* Add rate limiting later
* Add caching later

---

# Recommended Git Workflow

Main branches:

* main
* develop

Feature branch naming:

* feature/spotify-auth
* feature/search-ui
* feature/error-handling

Commit style:

* feat:
* fix:
* refactor:
* docs:

Example:
feat: add Spotify artist search endpoint

---

# Future Expansion Ideas

Potential future features:

* Genre visualization graphs
* Similar artist recommendations
* Playlist generation
* Audio feature analysis
* Genre evolution mapping
* User accounts
* Saved favorites
* AI-powered music discovery

---

# Expected Deliverables

The generated project should include:

* Fully structured backend
* Fully structured frontend
* Working local development environment
* Functional Spotify API integration
* Example environment variables
* README with setup instructions
* Proper dependency management

---

# Local Development Commands

Backend:

python -m venv venv

pip install -r requirements.txt

uvicorn app.main:app --reload

Frontend:

npm install

npm run dev

---

# Definition of Done (MVP)

The MVP is complete when:

* User can search an artist
* Backend successfully retrieves Spotify metadata
* Frontend displays genre information
* Secrets are secured
* Application runs locally without errors
* README includes setup instructions

---

# Coding Standards

Backend:

* Use type hints where possible
* Keep routes thin
* Place API logic in services

Frontend:

* Keep components modular
* Avoid large monolithic files
* Use reusable components

General:

* Clean folder structure
* Clear naming conventions
* Readable code
* Add comments where necessary

---

# Additional Notes

This project is intended both as:

1. A portfolio-quality software engineering project
2. A foundation for future music-tech experimentation

Prioritize:

* maintainability
* scalability
* clean architecture
* secure API practices
* developer experience

Avoid:

* tightly coupled frontend/backend logic
* hardcoded credentials
* overly complex architecture in MVP stage
