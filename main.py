"""Rank the Roblox games most likely to pass 100k visits in the next 30 days.

Model, fitted on the kit's 12 practice snapshots (see VALIDATION.md):
- Spike-free growth: one-day spikes are dropped (a day over 3x the median of
  the game's nonzero days), then a Theil-Sen log-linear fit gives the daily
  growth rate and the level at the last day. Projected 30-day visits use a
  damped rate (0.5x the fit, fit capped at 0.20/day): growth decays, it does
  not compound at the window rate.
- Staying power: favorites share (capped 0.10) and session length (capped
  25 min) multiply the projection; low-quality growers stall.
- New launches (7 or fewer nonzero days) are lotteries: flat or rising ones
  near 700-1500 visits/day score modestly, falling ones and launches over
  1800/day score zero (they are launch spikes that fade).
- Empty list unless at least 3 established games grow at 0.10/day or more:
  a week with no such growers is a no-breakout week, and any pick scores 0.
- Rank by projected visits / visits still needed to reach 100k, take the
  games at 0.6 or better, at most 10; if none qualifies, take the single
  best (a weak week still has a likeliest game).
- Viral fill: when 28 or more established games grow at 0.10/day, the week
  is viral, so over 10 breakouts are likely and the score denominator is
  capped at 10 picks; fill any free slots with the next-best games at 0.25
  or better, since extra picks then cost nothing.
Deterministic: no randomness, no clock, fixed constants.
"""
import json
import math
import os

IN_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
THR = 0.6
GATE = 3
VIRAL = 28
FILL = 0.25


def med(a):
    a = sorted(a)
    return a[len(a) // 2] if a else 0


def fit(dv):
    """Theil-Sen log slope and fitted level at the last kept day, spikes out."""
    nz = [d for d in dv if d > 0]
    m = med(nz)
    keep = [(i, d) for i, d in enumerate(dv) if d > 0 and d <= 3 * m]
    if len(keep) < 2:
        keep = [(i, d) for i, d in enumerate(dv) if d > 0]
    if len(keep) < 2:
        return 0.0, keep[-1][1] if keep else 0
    pts = [(i, math.log(d)) for i, d in keep]
    sl = sorted((pts[b][1] - pts[a][1]) / (pts[b][0] - pts[a][0])
                for a in range(len(pts)) for b in range(a + 1, len(pts)))
    r = sl[len(sl) // 2]
    li = keep[-1][0]
    lv = sorted(d * math.exp(r * (li - i)) for i, d in keep)
    return r, lv[len(lv) // 2]


def proj(lvl, r):
    if abs(r) < 1e-9:
        return lvl * 30
    return lvl * (math.exp(30 * r) - 1) / (math.exp(r) - 1)


def score(g):
    dv = g.get("daily_visits") or []
    if not dv:
        return 0.0, 0.0
    nz = sum(1 for d in dv if d > 0)
    fav = min(g.get("favorites", 0) / max(g.get("visits", 1), 1), 0.10)
    sess = min(g.get("avg_session_min", 1), 25.0)
    qm = math.exp(0.3 * math.log(max(fav, 0.005) / 0.05)
                  + 0.5 * math.log(max(sess, 1) / 14.0))
    need = 100000 - g.get("visits", 0)
    if nz <= 7:
        m3 = med(dv[-3:])
        last = dv[-1]
        lvl = max(m3, last) if nz == 1 else m3
        if (m3 and last < 0.8 * m3) or lvl > 1800:
            return 0.0, 0.0
        return proj(lvl, 0.08) * qm * 0.25 / need, 0.0
    r, lvl = fit(dv)
    r30 = min(max(r, -0.05), 0.20) * 0.5
    return proj(lvl, r30) * qm / need, r


def main():
    names = sorted(f for f in os.listdir(IN_DIR) if f.endswith(".in"))
    if not names:
        return
    cid = names[0][:-3]
    with open(os.path.join(IN_DIR, names[0])) as f:
        snap = json.load(f)
    games = [g for g in snap.get("games", []) if g.get("visits", 0) < 25000]
    scored = []
    strong = 0
    for g in games:
        s, r = score(g)
        if r >= 0.10:
            strong += 1
        scored.append((s, g["id"]))
    picks = []
    if not (strong < GATE and len(games) > 20):
        scored.sort(key=lambda t: (-t[0], t[1]))
        picks = [i for s, i in scored if s >= THR][:10]
        if strong >= VIRAL and len(picks) < 10:
            have = set(picks)
            picks += [i for s, i in scored
                      if i not in have and s >= FILL][:10 - len(picks)]
        if not picks and scored and scored[0][0] > 0:
            picks = [scored[0][1]]
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, cid + ".out"), "w") as f:
        f.write(json.dumps({"ranked": picks}))


if __name__ == "__main__":
    main()
