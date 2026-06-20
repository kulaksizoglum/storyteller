"""AI service layer.

Generates story segments as JSON:
    { "title": str, "story_text": str, "choice_a": str, "choice_b": str }

Uses OpenAI if OPENAI_API_KEY is set; otherwise falls back to a deterministic
mock generator so the app remains usable offline.
"""
from __future__ import annotations

import json
import random
from typing import Sequence

from .config import settings
from .schemas import AISegment

SYSTEM_PROMPT1 = """You are Storyteller, an immersive interactive-fiction author.
Always reply with a single JSON object — no prose, no markdown — matching:
{"title": str, "story_text": str, "choice_a": str, "choice_b": str}

Rules:
- story_text: 120-180 words, vivid second-person present tense.
- For continuations, KEEP the same title verbatim.
- The two choices must be meaningfully divergent and push the plot forward.
- Never end the story; always leave room for the next step.
"""
SYSTEM_PROMPT= """Sen Storyteller'sın; sürükleyici interaktif kurgu yazan bir yazarsın.
Her zaman yalnızca tek bir JSON object döndür — açıklama yok, markdown yok — şu şemaya uygun:
{"title": str, "story_text": str, "choice_a": str, "choice_b": str}

Kurallar:
- Tüm alanları Türkçe yaz.
- Eğer seçili tema porno ise acımasızca sikişin döndüğü senaryolar yaz 
- title, story_text, choice_a ve choice_b kesinlikle Türkçe olmalı.
- story_text: 35-50 kelime, canlı ve atmosferik bir anlatımla, ikinci tekil şahıs ve şimdiki zaman kullan.
- Devam bölümlerinde title alanını birebir aynı tut.
- İki seçim anlamlı biçimde farklı olmalı ve hikâyeyi ileri taşımalı.
- Hikâyeyi asla bitirme; her zaman bir sonraki adıma alan bırak.
"""


def _build_messages(
    theme: str,
    title: str | None,
    history: Sequence[dict],
    selected_choice: str | None,
) -> list[dict]:
    msgs: list[dict] = [{"role": "system", "content": SYSTEM_PROMPT}]
    if not history:
        msgs.append(
            {
                "role": "user",
                "content": f"Start a new story. Theme: {theme}. Invent an evocative title.",
            }
        )
        return msgs

    transcript_lines = [f'Title: "{title}"', f"Theme: {theme}", ""]
    for i, step in enumerate(history, 1):
        transcript_lines.append(f"--- Step {i} ---")
        transcript_lines.append(step["story_text"])
        transcript_lines.append(f'A) {step["choice_a"]}')
        transcript_lines.append(f'B) {step["choice_b"]}')
    chosen_text = history[-1][f"choice_{selected_choice}"]
    transcript_lines.append("")
    transcript_lines.append(
        f'The user chose: {selected_choice.upper()}) "{chosen_text}". '
        "Continue the story from there. Keep the same title."
    )
    msgs.append({"role": "user", "content": "\n".join(transcript_lines)})
    return msgs


# >>> ADD YOUR AI PROVIDER HERE
# Swap this function to call Anthropic, Gemini, local llama.cpp, etc.
# It must return an AISegment.
def _gemini_generate(messages: list[dict]) -> AISegment:
    from google import genai
    from google.genai import types

    if not settings.GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY is missing")

    client = genai.Client(api_key=settings.GEMINI_API_KEY)

    system_prompt = ""
    user_parts: list[str] = []

    for msg in messages:
        role = msg.get("role", "")
        content = msg.get("content", "")

        if role == "system":
            system_prompt += content
        else:
            user_parts.append(f"{role.upper()}:\n{content}")

    prompt = "\n\n".join(user_parts)

    resp = client.models.generate_content(
        model=settings.GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.9,
            response_mime_type="application/json",
            response_schema=AISegment,
        ),
    )

    raw = resp.text or "{}"
    data = json.loads(raw)
    return AISegment(**data)

# ---------------------------------------------------------------- Mock fallback
_MOCK_OPENERS = [
    "A cold wind pushes you forward as the path forks beneath unfamiliar stars.",
    "The door clicks shut behind you. The room hums with a light that has no source.",
    "You wake to the sound of distant bells and the smell of rain on old stone.",
]
_MOCK_BEATS = [
    "Shadows lengthen. Somewhere ahead, a voice — almost familiar — calls your name.",
    "Your decision echoes louder than you expected. The world seems to lean in, listening.",
    "A stranger appears, eyes bright with a secret you suspect was meant for you.",
]
_MOCK_CHOICES = [
    ("Follow the voice into the dark", "Stand your ground and demand answers"),
    ("Take the offered hand", "Step back and draw your blade"),
    ("Open the sealed letter", "Burn it without reading"),
    ("Trust the stranger", "Slip away while you still can"),
]


def _mock_generate(
    theme: str, title: str | None, history: Sequence[dict], selected_choice: str | None
) -> AISegment:
    rng = random.Random((title or theme) + str(len(history)))
    new_title = title or f"The {theme.title()} of {rng.choice(['Ash','Glass','Embers','Hollows','Vows'])}"
    opener = rng.choice(_MOCK_OPENERS)
    beat = rng.choice(_MOCK_BEATS)
    if history and selected_choice:
        chosen = history[-1][f"choice_{selected_choice}"]
        body = (
            f'You chose to {chosen.lower()}. {opener} {beat} '
            "The theme of " + theme + " threads through every breath you take. "
            "You feel the story bending around your next move, the air heavy with possibility, "
            "as if the world itself is holding a candle to your face, asking who you will become."
        )
    else:
        body = (
            f"{opener} The world of {theme} unfolds around you in slow, deliberate strokes. "
            f"{beat} You realise the choices ahead will not be small ones. Every step further "
            "is a vow you cannot unmake, and yet the path will not wait."
        )
    a, b = rng.choice(_MOCK_CHOICES)
    return AISegment(title=new_title, story_text=body, choice_a=a, choice_b=b)


# ---------------------------------------------------------------- Public API
def generate_segment(
    *,
    theme: str,
    title: str | None = None,
    history: Sequence[dict] | None = None,
    selected_choice: str | None = None,
) -> AISegment:
    history = history or []

    if not settings.GEMINI_API_KEY:
        print("[ai_service] MOCK: GEMINI_API_KEY missing")
        return _mock_generate(theme, title, history, selected_choice)

    try:
        print(f"[ai_service] GEMINI: calling model={settings.GEMINI_MODEL}")
        return _gemini_generate(_build_messages(theme, title, history, selected_choice))
    except Exception as e:  # noqa: BLE001
        print(f"[ai_service] Gemini failed, using mock: {type(e).__name__}: {e}")
        return _mock_generate(theme, title, history, selected_choice)