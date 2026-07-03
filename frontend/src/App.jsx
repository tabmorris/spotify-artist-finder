import { useEffect, useState } from "react";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000";

function App() {
  const [query, setQuery] = useState("");
  const [health, setHealth] = useState({ status: "checking" });
  const [healthError, setHealthError] = useState("");
  const [artist, setArtist] = useState(null);
  const [searchError, setSearchError] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  useEffect(() => {
    async function checkApiHealth() {
      try {
        const response = await fetch(`${API_BASE_URL}/health`);

        if (!response.ok) {
          throw new Error(`Backend responded with ${response.status}`);
        }

        const data = await response.json();
        setHealth(data);
        setHealthError("");
      } catch (apiError) {
        setHealth({ status: "offline" });
        setHealthError(apiError.message);
      }
    }

    checkApiHealth();
  }, []);

  async function handleSubmit(event) {
    event.preventDefault();

    const artistName = query.trim();

    if (!artistName) {
      setSearchError("Enter an artist name to search.");
      setArtist(null);
      return;
    }

    setIsLoading(true);
    setSearchError("");
    setArtist(null);

    try {
      const response = await fetch(
        `${API_BASE_URL}/spotify/artist/${encodeURIComponent(artistName)}`
      );
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail ?? "Artist search failed.");
      }

      setArtist(data);
    } catch (apiError) {
      setSearchError(apiError.message);
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <main className="app-shell">
      <section className="workspace">
        <header className="page-header">
          <p className="eyebrow">Spotify metadata MVP</p>
          <h1>Artist Metadata Explorer</h1>
          <p className="lede">
            Search Spotify artists and inspect their metadata.
          </p>
        </header>

        <form className="search-panel" onSubmit={handleSubmit}>
          <label htmlFor="search">Artist name</label>
          <div className="search-row">
            <input
              id="search"
              type="search"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="Try Radiohead, Beyonce, or Miles Davis"
            />
            <button type="submit" disabled={isLoading}>
              {isLoading ? "Searching..." : "Search"}
            </button>
          </div>
          {searchError && <p className="error form-message">{searchError}</p>}
        </form>

        {artist && (
          <section className="artist-panel">
            {artist.image_url && (
              <img
                className="artist-image"
                src={artist.image_url}
                alt={`${artist.artist_name} profile`}
              />
            )}
            <div className="artist-details">
              <div className="artist-heading">
                <h2>{artist.artist_name}</h2>
                <span>
                  {artist.popularity === null ? "Popularity unavailable" : `${artist.popularity}/100 popularity`}
                </span>
              </div>
              <div className="genre-list">
                {artist.genres.length > 0 ? (
                  artist.genres.map((genre) => <span key={genre}>{genre}</span>)
                ) : (
                  <p>No genres listed by Spotify for this artist.</p>
                )}
              </div>
              <a href={artist.spotify_url} target="_blank" rel="noreferrer">
                Open on Spotify
              </a>
            </div>
          </section>
        )}

        <section className="status-panel" aria-live="polite">
          <h2>Backend connection</h2>
          <p>
            Status: <strong>{health.status}</strong>
          </p>
          {health.app && <p>API: {health.app}</p>}
          {healthError && <p className="error">Error: {healthError}</p>}
        </section>
      </section>
    </main>
  );
}

export default App;
