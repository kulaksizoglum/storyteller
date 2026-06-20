import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../api";
import { LoadingState } from "../components/LoadingState";
import { ErrorState } from "../components/ErrorState";

const PRESETS = ["Fantasy", "Sci-fi", "Mystery", "Horror", "Adventure", "Romance"];

export function ThemeSelectionPage() {
  const [selected, setSelected] = useState("Fantasy");
  const [custom, setCustom] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  const theme = custom.trim() || selected;
  const canSubmit = theme.length > 0 && !loading;

  async function submit() {
    setLoading(true);
    setError(null);
    try {
      const res = await api.createStory(theme);
      navigate(`/story/${res.story_id}`);
    } catch (e) {
      setError(e.message ?? "Failed to create story");
      setLoading(false);
    }
  }

  if (loading) return <div className="container"><LoadingState label="Conjuring your tale..." /></div>;

  return (
    <div className="container fade-in">
      <h1 style={{ textAlign: "center" }}>Choose your world</h1>
      <p style={{ textAlign: "center", color: "var(--text-dim)", fontStyle: "italic" }}>
        Pick a theme — or invent your own.
      </p>

      <div className="themes">
        {PRESETS.map((t) => (
          <div
            key={t}
            className={`theme-chip ${selected === t && !custom ? "active" : ""}`}
            onClick={() => { setSelected(t); setCustom(""); }}
          >
            {t}
          </div>
        ))}
      </div>

      <label className="label" htmlFor="custom">Or a custom theme</label>
      <input
        id="custom"
        className="input"
        placeholder="e.g. Victorian steampunk heist"
        value={custom}
        onChange={(e) => setCustom(e.target.value)}
      />

      {error && <div style={{ marginTop: 16 }}><ErrorState message={error} onRetry={submit} /></div>}

      <div style={{ textAlign: "center", marginTop: "2.5rem" }}>
        <button className="btn" disabled={!canSubmit} onClick={submit}>
          Create Story
        </button>
      </div>
    </div>
  );
}
