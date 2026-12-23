"""Write the two-line entry: a reusable image prompt plus its forced detail.

Line 1 is a paste-ready prompt with a [subject] slot; the subject is lit
through a taped, cracked pane against a plain wall, so the same prompt stays
believable for a person, an animal, a plant, food, or a small object without
forcing a pose or a camera angle. The one worn detail is bound to the
subject by the light falling through it. Line 2 names that single detail.
"""

import os

PROMPT = (
    "[subject] lit through one cracked pane patched with yellowed tape, "
    "plain wall behind, close photo"
)
DETAIL = "yellowed tape over one cracked pane"


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(PROMPT + "\n" + DETAIL + "\n")


if __name__ == "__main__":
    main()
