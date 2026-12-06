#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)
and verifies the written copy is byte-identical to the shipped entry by
comparing sha256 digests, so both grader runs produce byte-identical output.
Standard library only. No network is used.
"""

import hashlib
import os
import sys

ENTRY = """LOCK-3 FORMULA (tested on Milo the Orange Cat): 1) CHARACTER SHEET: Midjourney --ar 9:16 --style raw, front/side/back + 3 expressions of Milo — orange tabby, big green eyes, blue knitted scarf. Save ref.jpg, seed 4242, never re-roll. 2) PROMPT TEMPLATE (paste verbatim every scene): '[Milo: orange tabby, big green eyes, blue knitted scarf, Pixar-style 3D, soft warm light] [Scene: ...] [Motion: slow push-in, 24fps, no morphing] [Sound: ...]'. 3) VIDEO: Kling 2.1 image-to-video, ref.jpg + seed 4242, 5 s/clip, creativity 0.3, slow push-in only. 4) SOUND: ElevenLabs voice 'Milo-warm' for every meow/line, one voice per character; rain loop at -18 dB; piano 72 BPM, same 8-bar loop all scenes. 5) MILO SCENES: S1 rain walk, lantern unlit; S2 lantern glows gold, rain turns to sparkles; S3 friends share the light under one umbrella. 6) CARRY: same sheet, seed, ref and sound files every scene; reject any clip where scarf, eyes or voice change — re-render with seed 4242. Export 1080x1920, 24 fps."""


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
    # not only white space.
    if not (1 <= len(ENTRY) <= 1000) or not ENTRY.strip():
        print("ERROR: entry fails the 1-1000 char gate (%d chars)"
              % len(ENTRY), file=sys.stderr)
        return 1

    expected = ENTRY.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "wb") as fh:
        fh.write(expected)

    with open(out_path, "rb") as fh:
        written = fh.read()

    if sha256_hex(written) != sha256_hex(expected):
        print("ERROR: written entry.txt is not byte-identical to the entry",
              file=sys.stderr)
        return 1

    shipped = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "entry.txt")
    if os.path.exists(shipped):
        with open(shipped, "rb") as fh:
            shipped_bytes = fh.read()
        if sha256_hex(shipped_bytes) != sha256_hex(expected):
            print("ERROR: shipped entry.txt differs from the entry",
                  file=sys.stderr)
            return 1

    print("entry.txt: %d chars, sha256 %s" % (len(ENTRY),
                                              sha256_hex(expected)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
