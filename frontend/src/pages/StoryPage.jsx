import { useCallback, useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { api } from "../api";
import { LoadingState } from "../components/LoadingState";
import { ErrorState } from "../components/ErrorState";
import { ChoiceButton } from "../components/ChoiceButton";

export function StoryPage() {
  const { id } = useParams();
  const storyId = Number(id);
  const [story, setStory] = useState(null);
  const [loading, setLoading] = useState(true);
  const [continuing, setContinuing] = useState(false);
  const [error, setError] = useState(null);

  const load = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      setStory(await api.getStory(storyId));
    } catch (e) {
      setError(e.message ?? "Failed to load story");
    } finally {
      setLoading(false);
    }
  }, [storyId]);

  useEffect(() => { void load(); }, [load]);

  async function choose(choice) {
    if (!story) return;
    setContinuing(true);
    setError(null);
    try {
      await api.continueStory(story.id, choice);
      const fresh = await api.getStory(story.id);
      setStory(fresh);
      window.scrollTo({ top: document.body.scrollHeight, behavior: "smooth" });
    } catch (e) {
      setError(e.message ?? "Failed to continue story");
    } finally {
      setContinuing(false);
    }
  }

  if (loading) return <div className="container"><LoadingState label="Opening the book..." /></div>;
  if (error && !story) return <div className="container"><ErrorState message={error} onRetry={load} /></div>;
  if (!story) return null;

  const steps = story.steps;
  const current = steps[steps.length - 1];
  const past = steps.slice(0, -1);

  return (
    <div className="container fade-in">
      <div className="title-block">
        <div className="theme-tag">{story.theme}</div>
        <h1>{story.title}</h1>
      </div>

      {past.map((s) => (
        <div key={s.id} className="story-segment past">
          {s.story_text}
          {s.user_choice && (
            <span className="choice-tag">
              → You chose: {s.user_choice === "a" ? s.choice_a : s.choice_b}
            </span>
          )}
        </div>
      ))}

      <div className="card fade-in" style={{ marginTop: "1.5rem" }}>
        <div className="story-segment">{current.story_text}</div>

        {continuing ? (
          <LoadingState label="The path shifts..." />
        ) : (
          <div className="choices">
            <ChoiceButton marker="A" text={current.choice_a} onClick={() => choose("a")} disabled={continuing} />
            <ChoiceButton marker="B" text={current.choice_b} onClick={() => choose("b")} disabled={continuing} />
          </div>
        )}

        {error && <div style={{ marginTop: 16 }}><ErrorState message={error} /></div>}
      </div>

      <div style={{ display: "flex", gap: "1rem", justifyContent: "center", marginTop: "2.5rem" }}>
        <Link to="/new" className="btn ghost">New Story</Link>
        <Link to="/stories" className="btn ghost">My Stories</Link>
      </div>
    </div>
  );
}
