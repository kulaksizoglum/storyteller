export function ChoiceButton({ marker, text, disabled, onClick }) {
  return (
    <button className="choice-btn" disabled={disabled} onClick={onClick}>
      <span className="marker">Choice {marker}</span>
      {text}
    </button>
  );
}
