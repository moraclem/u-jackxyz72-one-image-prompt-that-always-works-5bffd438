# Yellowed Tape Over One Cracked Pane

[![bounty](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/moraclem/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/moraclem/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

Entry for the make.fun bounty
[One Image Prompt That Always Works](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438).

The program writes a two-line entry. Line 1 is a reusable image-generation
prompt with a `[subject]` slot: the subject is lit through a cracked pane
patched with yellowed tape, against a plain wall, in a close photo. Because
the prompt fixes the light rather than a pose or a camera angle, it stays
believable for a person, an animal, a plant, food, or a small object. The
scene forces exactly one worn, physical detail into the frame — a repair
someone made and left — and binds it to the subject through the light
falling past it, instead of leaning on generic quality words. Line 2 names
that single detail plainly. The whole file stays within the 140-character
gate.

## Run

```sh
python3 -P -s main.py
```

That writes `/output/entry.txt`. For a local test, point `ENTRY_OUT` at a
scratch path:

```sh
ENTRY_OUT=/tmp/entry.txt python3 -P -s main.py
```

Python standard library only; no dependencies.
