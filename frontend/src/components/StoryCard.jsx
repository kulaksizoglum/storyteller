import { Link } from "react-router-dom";

export function StoryCard({ story }) {
  const updated = new Date(story.updated_at).toLocaleString();
  return (
    <Link to={`/story/${story.id}`} className="card story-card">
      <h2 style={{ margin: 0 }}>{story.title}</h2>
      <div className="meta">
        <span style={{ color: "var(--accent)", letterSpacing: "0.2em", textTransform: "uppercase", fontSize: "0.75rem" }}>
          {story.theme}
        </span>
        <span style={{ margin: "0 0.5rem" }}>·</span>
        Updated {updated}
      </div>
    </Link>
  );
}
