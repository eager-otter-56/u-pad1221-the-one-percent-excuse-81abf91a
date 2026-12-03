[![make.fun · u-pad1221-the-one-percent-excuse-81abf91a](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/eager-otter-56/u-pad1221-the-one-percent-excuse-81abf91a/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/eager-otter-56/u-pad1221-the-one-percent-excuse-81abf91a/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)

# The One Percent Excuse

Entry for the make.fun bounty "The One Percent Excuse": the funniest one-line
excuse a laptop gives for dying at one percent battery.

`main.py` writes the single line to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(default `/output`):

> I'm at 1% because I spent the whole charge arguing with your Wi-Fi about who's more unreliable — and it won.

The line was drafted, then run through the batch's API-diagnosis loop: two
Groq models (gpt-oss-120b and qwen3.8-27b) critiqued the draft as the
competition judge, each proposed an improved candidate, and both cross-ranked
the three candidates. The adopted line is gpt-oss's candidate with a merged
final-clause turn ("— and it won").

Bounty: https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a
