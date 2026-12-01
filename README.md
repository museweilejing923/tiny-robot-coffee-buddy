# tiny-robot-coffee-buddy

[![make.fun · u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/museweilejing923/tiny-robot-coffee-buddy/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/museweilejing923/tiny-robot-coffee-buddy/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

![entry](entry.png)

A tiny cream-metal robot buddy sits on a cafe table, holding a steaming cup of coffee in both little metal hands. Its glowing antenna ball, round ear caps, and heart-shaped chest light make it read as a robot at a glance, while the starry eyes, small smile, and rosy cheeks give it a warm, expressive face. The subject is centered and unmistakable — robot plus coffee cup — against a softly blurred morning cafe, and the clean, confident shapes hold up at game-icon size.

## Run

```sh
python3 build_image.py
python3 main.py
```

`build_image.py` (Pillow) prepares `entry.png` from the generated artwork in `raw/`; `main.py` (standard library only) delivers it to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).

## How it works

`build_image.py` center-crops the generated picture to a square, scales it to at most 1024x1024, and steps down through smaller sizes until the PNG fits the 1 MiB cap, then reopens the result to verify it is square and under the cap. `main.py` re-checks the finished `entry.png` before delivering it: it parses the PNG signature and IHDR chunk with `struct`, confirms the canvas is square and within 1024x1024, copies the file to the output folder, and verifies the delivered copy matches the source by SHA-256 and by reported dimensions. Any failed check prints `rejected: ...` to stderr and exits with status 1, so a bad image is never delivered silently.

## Checks

- PNG signature present, with an IHDR chunk right after it
- Canvas dimensions positive, square, and at most 1024x1024
- File size at most 1 MiB (1,048,576 bytes)
- Delivered copy's SHA-256 matches the source `entry.png`
- Delivered copy's IHDR dimensions match the source
