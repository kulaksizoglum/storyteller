import { Link } from "react-router-dom";

export function HomePage() {
  return (
    <div className="container hero fade-in">
      <h1>Storyteller</h1>
      <p>
        Step into a tale that bends around your every choice. Whisper a theme and an AI scribe
        will weave the rest, one fateful decision at a time.
      </p>
      <Link to="/new" className="btn" style={{ display: "inline-block" }}>
        Start Story
      </Link>
    </div>
  );
}
