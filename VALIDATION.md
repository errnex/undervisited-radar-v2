# Validation

Model: spike-free Theil-Sen log growth + level, damped 30-day projection,
quality multiplier (favorites share, session length, both capped), young
launch lottery path, no-breakout gate (fewer than 3 growers at 0.10/day
means an empty list), rank by projected/needed visits, take >= 0.6, max 10.
Tune set p01-p08, confirm set p09-p12 + ex1. Scored with the official
checker (`node examples/reference/checker/pack/main.ts`).

## Variants

| Variant | Hypothesis | Dev pts | Passes | Mean | Correct? | Notes |
|---|---|---|---|---|---|---|
| V0 baseline | exponential projection, damp 0.65, thr 0.5, no gate/quality | 52 | 7/13 | 0.37 | yes | launch spikes rank top; no-breakout weeks pick 10 |
| V1 | V0 + spike cleaning + young lottery path | 28 | 4/13 | 0.28 | yes | worse: young launches over-ranked; rejected |
| V2 | V1 + quality weights + young discount 0.25 + gate + top-1 fallback | 84 | 11/13 | 0.69 | yes | p01, p02 miss 0.4 by 0.01 |
| V3 | V2 + tuned qf 0.3, qs 0.5, damp 0.5, rmax 0.18, thr 0.5 | 100 | 13/13 | 0.755 | yes | p01 fixed by capped quality + short list |
| V4 final | V3 + rmax 0.20, thr 0.6, viral fill, edge guards | 100 | 13/13 | 0.773 | yes | promoted |

## Final per-case scores (official checker)

| Case | Score | Bar | Pass | Picks |
|---|---|---|---|---|
| ex1 | 1.000 | 1.0 | yes | 1 |
| p01 | 0.613 | 0.4 | yes | 2 |
| p02 | 0.613 | 0.4 | yes | 2 |
| p03 | 0.637 | 0.4 | yes | 4 |
| p04 | 0.655 | 0.4 | yes | 5 |
| p05 | 0.637 | 0.4 | yes | 2 |
| p06 | 0.637 | 0.4 | yes | 7 |
| p07 | 0.646 | 0.4 | yes | 10 |
| p08 | 0.867 | 0.4 | yes | 10 |
| p09 | 0.742 | 0.4 | yes | 10 |
| p10 | 1.000 | 0.4 | yes | 0 |
| p11 | 1.000 | 0.4 | yes | 0 |
| p12 | 1.000 | 0.4 | yes | 0 |

Split: tune p01-p08 mean 0.663 (8/8 pass); confirm p09-p12 + ex1 mean 0.948
(5/5 pass). Total 100/100.

## Correctness gate

- Every case run twice: byte-identical outputs.
- Runtime 0.05-0.19 s per case (cap 2 s).
- Outputs are valid JSON, at most 10 ids, all eligible, no repeats.
- Degenerate inputs (no games, missing games key, all-zero or empty daily
  visits, single game, 340-game snapshot) all exit 0 with a valid answer.

## Reproduce

`./validate.sh` (needs the kit at
`~/workspace/makefun/undervisited-radar-kit/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4-kit/`).
