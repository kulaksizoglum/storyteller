import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api";
import { LoadingState } from "../components/LoadingState";
import { ErrorState } from "../components/ErrorState";
import { StoryCard } from "../components/StoryCard";

export function StoryListPage() {
  const [stories, setStories] = useState(null);
  const [error, setError] = useState(null);

  async function load() {
    setError(null);
    try {
      setStories(await api.listStories());
    } catch (e) {
      setError(e.message ?? "Failed to load stories");
    }
  }
  useEffect(() => { void load(); }, []);

  return (
    <div className="container fade-in">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <h1 style={{ margin: 0 }}>My Stories</h1>
        <Link to="/new" className="btn">New Story</Link>
      </div>

      {error && <div style={{ marginTop: 24 }}><ErrorState message={error} onRetry={load} /></div>}
      {!stories && !error && <LoadingState label="Gathering your tales..." />}
      {stories && stories.length === 0 && (
        <p style={{ color: "var(--text-dim)", marginTop: "2rem", fontStyle: "italic" }}>
          You haven't begun a story yet. The first page is always the hardest.
        </p>
      )}

      {stories && stories.length > 0 && (
        <div className="story-grid">
          {stories.map((s) => <StoryCard key={s.id} story={s} />)}
        </div>
      )}
    </div>
  );
}
