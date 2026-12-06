# Best AI Video Formula for Animation — Lock Character, Sound & Quality

Entry for the make.fun bounty: https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804

[![Bounty](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/freysiatiara/ai-video-formula-20261206/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/freysiatiara/ai-video-formula-20261206/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video: prompt template, workflow, tool chain and exact settings that lock one character, one sound and one look across every scene — applied scene by scene to "Milo the Orange Cat and the Rain Lantern".

## How it works

`main.py` (Python stdlib only) writes the formula to the output path resolved as `ENTRY_OUTPUT`, else `OUTPUT_DIR`/`MAKEFUN_OUTPUT_DIR`, else `/output/entry.txt`. The formula was selected by pairwise head-to-head from 15 drafted candidates against the judge brief: full formula first, then character lock, sound lock, quality lock, and repeatability.

Run it:

```sh
python3 main.py
```

## The formula (977 characters)

A Pixar-style 3D pipeline (Midjourney character sheet + `--cref` reference, Runway Gen-4 and Kling 2.1 video, ElevenLabs voices, Suno piano) with a fixed seed (135791), a fixed character sheet for Milo, one voice per character, 1080x1920 at 24fps, and last-frame-to-first-frame carryover so the same cat, sound and look survive every scene.
