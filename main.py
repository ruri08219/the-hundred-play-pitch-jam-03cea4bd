#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program.

Writes one original four-line game pitch to /output/entry.txt.
Standard library only. Deterministic: no network, no randomness,
no reads of files outside this repository.
"""

import os
import stat
import tempfile

PITCH = (
    "The Understudy\n"
    "Every night the lead actor forgets a different scene, and only you \u2014 "
    "the understudy who never rehearsed \u2014 can improvise the play back to "
    "life before the audience notices.\n"
    "The curtain rises, the lead freezes mid-line, and in the first thirty "
    "seconds you pick one of three whispered prompts, deliver the line, and "
    "watch the scene either bloom or collapse around you.\n"
    "Each run the Forgotten Scene wheel picks a new scene to lose and a new "
    "heckler in the stalls, and every line you improvise is written into "
    "the script \u2014 so the play you save tonight is never the play you "
    "saved last night.\n"
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = PITCH.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    # Ensure the final file carries mode 0644 even if it already existed.
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
