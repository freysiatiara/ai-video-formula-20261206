"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the winning formula (selected by pairwise head-to-head from 15
drafted candidates) to the output path resolved as: env ENTRY_OUTPUT,
else OUTPUT_DIR / MAKEFUN_OUTPUT_DIR, else /output/entry.txt.
Stdlib only. Deterministic. No extra output written into the file.
"""

import os

ENTRY = (
    "FORMULA: Milo the Orange Cat & the Rain Lantern. "
    'TEMPLATE: "Pixar-style 3D, 9:16, 24fps, seed 135791 | CHAR: Milo [sheet] '
    '| ACTION: [x] | LIGHT: warm gold | CAM: [move]". '
    'CHARACTER LOCK: sheet="Milo, small orange tabby cat, big green eyes, '
    'blue knitted scarf, white chest"; seed 135791; ref milo_ref.png '
    "(Midjourney --cref) as first frame in Runway + Kling every scene. "
    "WORKFLOW: 1) Midjourney sheet. 2) Runway S1+S3, motion 5, slow push. "
    '3) Kling S2 sparkle morph. 4) ElevenLabs: Milo "Kitten-Warm", narrator '
    '"Brian", friends "Poppy"/"Finn". 5) Suno piano 70BPM. '
    "SOUND: rain -20dB, piano -14dB, meow -8dB, chime S2, swell +4dB S3. "
    "QUALITY: 1080x1920, 24fps, Pixar 3D, warm, motion low, \u22645%/s, "
    "denoise 0.3. "
    'SCENES: S1 "Milo walks alone in gentle rain, lantern unlit"; '
    'S2 "lantern lights gold, rain turns to sparkles"; '
    'S3 "Milo shares light with friends under one umbrella". '
    "CARRYOVER: last frame = next first frame; seed+sheet verbatim; "
    "reject drifted frames; same LUT + stems."
)


def resolve_output_path():
    """Resolve the output path without ever defaulting to cwd-relative."""
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Read-back self-check: the gate requires UTF-8 text of 1-1000
    # characters, not only whitespace. Fail loudly instead of shipping
    # an invalid entry; this never alters the entry text itself.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("self-check failed: written text differs from ENTRY")
    if not 1 <= len(written) <= 1000 or not written.strip():
        raise SystemExit("self-check failed: entry outside 1-1000 char gate")


if __name__ == "__main__":
    main()
