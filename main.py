"""Your Phone at 3%: A One-Line Comedy Contest entry.

Writes one original funny sentence (at most 140 characters), spoken by a
phone whose battery has just hit 3%, to /output/entry.txt.

The joke is built around a concrete, instantly visual situation rather
than generic last words: the owner is draining the phone's final charge
by using it as a flashlight to hunt for the charger, while the charger
has been under the pillow the whole time. The reveal lands at the very
end of the sentence, which is where a one-liner wants its punch.
"""

import os

# The line, tightened after a first local run: dropping "and dying"
# (the 3% already says it) and contracting "that has" keeps the setup
# lean, gets to the pillow reveal faster, and leaves the sentence
# comfortably inside the limit instead of feeling crammed. It is kept
# as a named constant so the entry text is easy to audit against the
# 140-character gate.
LINE = (
    "I'm at 3%, so please stop using me as a flashlight "
    "to find the charger that's been under your pillow this whole time."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local fallback for running outside the grader sandbox, where
        # /output may not exist or may not be writable.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
