"""Your Job in 2027: a one-line prediction/roast about AI vs a real job.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3, standard library only, no network access at run time.
Deterministic: the same text is written on every run.
"""

import os

ENTRY_TEXT = (
    "By 2027, AI reads every X-ray before the radiologist's coffee cools "
    "-- the doctor's job is rubber-stamping a machine that never blinks."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT", "out"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
