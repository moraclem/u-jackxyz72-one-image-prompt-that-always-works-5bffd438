"""Write the two-line entry: a reusable image prompt plus its forced detail.

Line 1 is a paste-ready prompt with a [subject] slot; it pins the subject
beside a window in grey daylight so the scene stays believable for a person,
an animal, a plant, or an object. Line 2 names the one concrete detail the
prompt forces into the frame.
"""

import os

PROMPT = (
    "[subject] by a window, one cracked pane patched with yellowed tape, "
    "grey daylight, straight-on photo"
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
