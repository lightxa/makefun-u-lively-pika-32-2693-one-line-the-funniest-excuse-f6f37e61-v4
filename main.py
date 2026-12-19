#!/usr/bin/env python3
"""BossTranslate: Late, But Professionally.

Writes one App Store style entry text to the competition output path.
Deterministic, standard library only, no network or input files.
"""

import os
from pathlib import Path

ENTRY = """BossTranslate turns "I snoozed nine times" into a boss-ready late note in one tap.
\u2022 Pick the real reason: snooze, traffic, cat on keyboard, mystery train
\u2022 Choose Honest, Corporate, or Dramatic tone
\u2022 Get a believable excuse, realistic ETA, and copy-ready apology
Never send "traffic lol" again. Download BossTranslate and be late, but professionally."""


def main() -> None:
    # Gate guard: the sealed scorer accepts 1 to 500 characters of UTF-8
    # text that is not only white space.
    if not 1 <= len(ENTRY.strip()) <= 500:
        raise ValueError("entry text is outside the 1 to 500 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
