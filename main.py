#!/usr/bin/env python3
"""Write one short excuse text for waking up two hours late.

The message is fixed, so every run produces byte-identical output.
It is validated against the competition caps before anything is
written: 1-180 characters and under 25 words.
"""

from pathlib import Path

ENTRY = (
    "Boss, sorry: woke two hours late. My alarm rang in my dream, "
    "I snoozed it twice, and dream-me said 'five more minutes.' "
    "Sprinting in."
)

MAX_CHARS = 180
MAX_WORDS = 24  # the brief says under 25 words; stay strictly below


def validate(text: str) -> None:
    """Fail hard if the message breaks any cap or leaves the scenario."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single text message, one line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, cap is {MAX_WORDS}")
    # The scenario, stated plainly so the message can never drift off it:
    # addressed to the boss, and exactly two hours late.
    if not text.startswith("Boss,"):
        raise ValueError("entry must be addressed to the boss")
    if "two hours late" not in text:
        raise ValueError("entry must say the sender is two hours late")
    text.encode("utf-8")  # must be valid UTF-8 text


def output_path() -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
