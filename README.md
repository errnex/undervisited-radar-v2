[![make.fun · u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/errnex/undervisited-radar-v2/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/errnex/undervisited-radar-v2/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

# Undervisited Radar v2

Ranks the Roblox games under 25k visits most likely to pass 100k in 30 days.

Model: drop one-day spikes, fit a robust log-linear growth rate and level,
project 30 days with a damped rate, weight by staying power (favorites
share and session length, both capped), treat new launches as lotteries
(falling launches and launches over 1800/day score zero), and answer with an
empty list when fewer than 3 established games grow at 0.10/day (a
no-breakout week). Rank by projected visits over visits still needed, take
0.6 or better, at most 10. Standard library only, deterministic.

Run: put one snapshot at `/input/<id>.in`, run `python3 main.py`, read
`/output/<id>.out`.

Validation: 100/100 on the 13 dev cases with the official checker (13/13
pass, mean score 0.773). Details in VALIDATION.md; reproduce with
`./validate.sh`.
