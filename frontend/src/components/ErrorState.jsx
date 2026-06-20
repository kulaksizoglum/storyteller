export function ErrorState({ message, onRetry }) {
  return (
    <div className="error">
      <strong>Something went wrong.</strong>
      <div style={{ marginTop: 6, opacity: 0.85 }}>{message}</div>
      {onRetry && (
        <button className="btn ghost" style={{ marginTop: 12 }} onClick={onRetry}>
          Try again
        </button>
      )}
    </div>
  );
}
