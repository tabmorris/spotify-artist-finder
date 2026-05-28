import { useEffect, useState } from "react";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000";

function App() {
  const [query, setQuery] = useState("");
  const [health, setHealth] = useState({ status: "checking" });
  const [error, setError] = useState("");

  useEffect(() => {
    async function checkApiHealth() {
      try {
        const response = await fetch(`${API_BASE_URL}/health`);

        if (!response.ok) {
          throw new Error(`Backend responded with ${response.status}`);
        }

        const data = await response.json();
        setHealth(data);
        setError("");
      } catch (apiError) {
        setHealth({ status: "offline" });
        setError(apiError.message);
      }
    }

    checkApiHealth();
  }, []);

  function handleSubmit(event) {
    event.preventDefault();
    // TODO: Call a backend Spotify search endpoint after Spotify integration is added.
  }

  return (
    <main className="app-shell">
      <section className="workspace">
        <header className="page-header">
          <p className="eyebrow">Spotify metadata MVP</p>
          <h1>Genre Metadata Explorer</h1>
          <p className="lede">
            Search UI placeholder for the next phase. Spotify credentials will stay on the backend.
          </p>
        </header>

        <form className="search-panel" onSubmit={handleSubmit}>
          <label htmlFor="search">Artist, album, or track</label>
          <div className="search-row">
            <input
              id="search"
              type="search"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="Search placeholder"
            />
            <button type="submit">Search</button>
          </div>
        </form>

        <section className="status-panel" aria-live="polite">
          <h2>Backend connection</h2>
          <p>
            Status: <strong>{health.status}</strong>
          </p>
          {health.app && <p>API: {health.app}</p>}
          {error && <p className="error">Error: {error}</p>}
        </section>
      </section>
    </main>
  );
}

export default App;

