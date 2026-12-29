# Brief: referee A on page fourteen, the lopsided junction (29 Dec 2026)

Attack [`src/lobster/LONG_ARMS_14.md`](../../src/lobster/LONG_ARMS_14.md) §§0-3 (the written argument); read
[`LONG_ARMS_13.md`](../../src/lobster/LONG_ARMS_13.md), [`long_arms_8_B_29dec.md`](../proofs/long_arms_8_B_29dec.md) §§0-2
and [`LONG_ARMS_12.md`](../../src/lobster/LONG_ARMS_12.md) (three pieces). Claim: for S at least 16w, Y at least 4S+100w,
2S+24w to Y-2S-24w for X-Y, N has its root on top at every z from 12w to |N|-2w except two windows of fixed width, for
any |B|/S. One writer, unrefereed; the step to real node counts is not written.

**Where to push.** (1) §1: the three shapes, their ranges and the room a free end has to move. (2) §2: the four rows'
ranges and overlaps at the worst sizes allowed by the hypotheses. (3) §3: the new row: boundaries, halfway, (a)-(d) for
every moved edge, including three-piece P and F above; the other two rows and the sliver near |B|+3w; does the union
really cover every z outside the windows? (4) Your own program, not the writer's, building by the named row in exact
arithmetic at the extreme sizes, with controls that must fail. (5) Is S at least 16w consistent with page eight's rough
model (a parent stretch of up to w), and is anything lost going to real nodes? (6) §5: is the example really outside
README §43.8 and §43.10? §4 is an Observation; do not spend on it.

**Model: Sonnet** (first referee pass). About a fifth is your own lead. Report verdict (stands / stands with a small
repair / fails, with the smallest case) in `tools/meet/referee/long_arms_14_A.md`; report ONCE to the deputy, under 120
words. Branch `claude/youthful-keller-1aenwz` only; pull before push; nothing to main; no PR; change no one else's files.
