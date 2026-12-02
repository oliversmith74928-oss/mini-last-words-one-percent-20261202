"""Last Words at One Percent — entry program.

Writes a single line — the last words of a phone battery at 1% —
to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic: the same line
is written on every run. Only the Python standard library is used,
and the program writes only into the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (falling back to /output).
"""

import os

LAST_WORDS = "Tell my charger I loved it. Tell the Wi-Fi I never trusted it. And tell my owner I died at 1% — with 47 tabs still open."
# Measured length: 122 characters (limit 1-200 per RULES.txt).


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LAST_WORDS + "\n")


if __name__ == "__main__":
    main()
