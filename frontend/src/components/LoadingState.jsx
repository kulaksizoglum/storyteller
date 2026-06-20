export function LoadingState({ label = "The story unfolds..." }) {
  return (
    <div className="loading">
      <div className="dots">
        <span className="dot" />
        <span className="dot" />
        <span className="dot" />
      </div>
      <div>{label}</div>
    </div>
  );
}
