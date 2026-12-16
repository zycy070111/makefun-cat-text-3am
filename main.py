"""The Funniest One-Line Text From Your Cat at 3 A.M. - make.fun entry.

Writes exactly one line, at most 120 characters, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt): the deadpan
incident report a cat texts at 3 a.m. after winning a staring
contest with the wall and drowning your charger.
"""
import os

MAX_CHARS = 120

# The joke is the cat's deadpan incident report: twenty minutes of
# staring at nothing (very cat), the wall "blinking first" (the cat
# won, obviously), then a small domestic crime confessed in passing
# and closed with a flat "sorry" that fools no one.
LINE = (
    "wake up. i stared at the wall for 20 minutes and it blinked "
    "first. also your charger is in my water bowl. sorry."
)


def validate(text):
    """Exactly one line, non-empty, inside the 120-character cap."""
    assert text.strip(), "line must not be only whitespace"
    assert text == text.strip(), "line must not have padding"
    assert "\n" not in text and "\t" not in text, "line must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1-120 chars"
    assert len(text.encode("utf-8")) <= MAX_CHARS, "line over 120 UTF-8 bytes"
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(LINE)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the line"
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
