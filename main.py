#!/usr/bin/env python3
"""Milo Animation Formula — scene-locked prompt formula.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the output is a fixed string, byte-identical on every run.
The entry text is 974 characters, inside the competition gate of 1-1000.
"""

import hashlib
import os

ENTRY_TEXT = """MILO FORMULA — Milo the Orange Cat and the Rain Lantern.

LOCK (verbatim every prompt): Milo, small orange tabby, 3 dark-ginger forehead stripes, amber eyes, cream belly, faded red scarf, 3/4 view, eye level. Seed 7701. 1280x720, 24fps, 35mm, f/2.8, teal shadows #1B2A33, lantern amber #FFB347, wet cobbles, rain, grain 8%.

TEMPLATE: [LOCK] + [SCENE] + [CAMERA] + [SOUND] + [GRADE: ACES, contrast 1.15, saturation 1.05].

SOUND LOCK: rain -18dB, lantern hum 220Hz -24dB, soft steps, A-minor piano 72bpm, chime per cut.

WORKFLOW: Runway Gen-4 10s CFG 7.5 → Kling 2.1 4K upscale → DaVinci (LUT MiloRain.cube) → Reaper mix → QC stripes/scarf/eyes per frame; reject drift, same seed.

SCENES: 1 Rainy street, wide, Milo enters left. 2 Alley puddle, low angle, reflection. 3 Shop window close-up, first lantern glow. 4 Milo reaches lantern, push-in, hum rises. 5 Lantern lit, warm halo, rain slows. 6 Dawn, glow fades, Milo asleep. Same LOCK, same sound bed, cut on the chime.
"""


def main() -> None:
    # Gate self-check: the competition scores entry.txt only when it is
    # UTF-8 text of 1-1000 characters and not only white space. Fail loudly
    # instead of writing an entry the gate would refuse.
    assert ENTRY_TEXT.strip(), "entry text must not be only white space"
    assert 1 <= len(ENTRY_TEXT) <= 1000, (
        f"entry text is {len(ENTRY_TEXT)} chars, gate is 1-1000"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    digest = hashlib.sha256(ENTRY_TEXT.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars, sha256 {digest})")


if __name__ == "__main__":
    main()
