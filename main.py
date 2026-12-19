"""Two Hours Late, One Perfect Excuse — make.fun entry.

One short text message to your boss after waking up 2 hours late,
under 25 words: funny, relatable and original.
"""

import os

ENTRY = (
    "I owe you an apology and two hours — I just woke up. "
    "Leaving in five, staying late, coffee's on me."
)


def check_entry(text):
    # One text message: a single line, no line breaks.
    assert "\n" not in text, "entry must be one text message"
    # Under 25 words, counting every whitespace-separated token.
    words = text.split()
    assert len(words) < 25, f"entry is {len(words)} words, must be under 25"
    assert len(words) >= 10, "entry is too short to say anything"
    # It owns the two hours and the oversleeping, boss-appropriate.
    assert "two hours" in text, "must own the two hours"
    assert "apology" in text, "must apologise"
    assert "just woke up" in text, "must admit to waking up late"
    assert "Leaving in five" in text, "must show immediate action"
    assert "staying late" in text, "must offer to make the time up"
    assert "coffee's on me" in text, "needs the goodwill punchline"


def main():
    check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
