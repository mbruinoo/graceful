<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee BV on band2 REPORT §2–§4: no gap found

I found no mathematical gap. The two-pointer lemma, the band-star invariants, the staircase plan, the gadget, the hand case count on (O, E) and the excursions all hold. I replayed the hand rules myself, written straight from the text, with literal Lemma IC checks at every insertion. There were 0 failures. The problems I did find are in wording and notation (items 1–7 below); none of them affects the argument.

## What I checked, item by item

**(1) Two-pointer lemma.** I re-derived it from Lemma IC. In label coordinates, write the left receiver as L = b and the right receiver R as top index t, where index t sits at label p + (band points) + t.
- Feeding L, then taking gap g gives t−1 with r unchanged; taking gap g+1 gives t+1 with r+1.
- Feeding R, then taking gap g gives b−1 with r+1; taking gap g+1 gives b+1 with r unchanged.

These hold for every r ≥ 1, including r = 1, at the label-range ends, and when a receiver does not exist. I checked this exhaustively on every graceful placement with m ≤ 9 edges, every usable gap, both feeds and both gap choices: 400,888 checks, 0 failures (`twoptr.out`).

**(2) Band star.** g' ∈ {g, g+1}, so the gap stays in [p+1, p+1+#band points]. New points therefore always land between the blocks, bottom labels never change, and the top block stays contiguous. When a pointer is outside its block it is at c, at a band point, or at nothing at all. In each case it is only carried, never fed, and usability does not depend on the receiver existing. In the staircase b never drops below 0.

**(3) Plan and (4) hand count.** I checked by hand and then by replay:
- cost = (unfilled straights) + |1 − δ + sr − sc|;
- each (O, E) case;
- the capacity claim for O ≥ 1;
- the gadget for O = 0, E ≡ 3 (mod 4), including E−1 = 2 and E−1 ≥ 6.

All correct.

**(5) Leftover leaves.** An excursion H+H− or V−V+ returns (b, t) to the same point with r one larger. I confirmed this by replay.

## Replay of the hand rules (my own code, no band2 code)

Everything is in `/home/user/graceful/src/attack2/explore/referee_band2_BV/`. `walk.py` builds the plan exactly as §3 states it, then replays it. At each insertion it checks:
- the crossing set is {r..m};
- the receiver label equals the intended arm vertex;
- the placement is graceful.

At the end it checks that c is at 0, the tree is D(β; s), and each arm was fed exactly s_i times.

| Run | Cases | Failures |
|---|---|---|
| k ≤ 7, sizes ≤ 5, β = 1 and 2 (792 multisets each) | 9,504 runs: even turns placed first, last, and 3 random shuffles each | 0 (`walk_small.out`) |
| Random, k up to 100, sizes up to 30; all-even, all-odd and one-odd classes included; k varied mod 4 | 276 | 0 (`walk_rand.out`) |
| Every (O, E) with O, E ≤ 30 | 1,922 | 0 (`grid.out`) |

Two sanity checks, both in `sanity.out`:
- With β = 0 the replay fails exactly in the classes where the text's cost is 1. Every (O, E) class, gadget included, is exercised.
- When I flipped one gap choice, the checker caught it every time except where the flip gave the same labelled tree (two leaves of the same vertex swapped).

What I expected before running anything is in `EXPECTED.txt`; results are appended there.

## Wording and notation fixes (all minor)

1. **§2, r = 1.** "Receivers … old label R−1" (feed L, gap g) and "old L+1" (feed R, gap g+1) are wrong when r = 1: the moved receiver is then the new point, as Lemma C says. In the exhaustive check this wording fails in exactly 4,170 of the r = 1 cases and in no case with r ≥ 2. It does occur in the walk (p = 0, for example a single odd arm) but is harmless there, because b and t are label coordinates. **Repair:** state the lemma in label coordinates, or add "for r = 1, the new point".
2. **§2 "Consequence".** "The pointers only see vertices outside the growing middle region" is false as written: b > p and t ≤ 0 are band points, as §2 itself says a few lines later. Nothing uses it. **Repair:** delete it, or keep only "r never decreases".
3. **§2 "outside, the pointer points at c or a band leaf".** Add "or at no vertex" (t > q, or b = −1).
4. **§3, E even with O ≥ 1.** "Free split as above" skips the fact that the last turn's straight is forced to its own side (+1 if δ = 1, −1 if δ = 0). **Repair:** choose d' = 0 or −1 when δ = 1, and any d' of the right parity when δ = 0. Also add the one-line capacity proof: with O ≥ 1, T−1 ≥ x, so ⌊(T−1)/2⌋ ≥ ⌊x/2⌋ = ⌈(x−1)/2⌉.
5. **Gadget.** "Top label p+2" should read "top index p+2", since the labels are p+1..p+q. With the gadget, extra centre leaves go above index p+2, not "above p+1".
6. **The 3, 1, 2 example** is recipe.py's walk, not the hand rules: the 3-arm turn has a run of 3 with the 2-arm on a straight column. Its edge list is correct; I replayed it. The hand-rule walk would be H+ (1-arm, top index 2), V−V+ V+ (3-arm), H+H− (2-arm at top index 1), with the centre leaf at top index 3.
7. **The (2,2,2) string `H+V+H+H−V−H+`** uses V+ = "t up", while the 3,1,2 example and the excursion notation use V+ = "t down". Both strings replay to valid builds under either sign convention (`examples.py`). Under the "t down" convention, though, (2,2,2) is a different walk with no gadget. **Repair:** fix one convention for V.

## Note on files

Nothing was edited outside my directory and nothing was committed. `src/attack2/` is matched by `.gitignore` (line 43), so these files, and band2 itself, will not be committed without `git add -f`.

Files are in `/home/user/graceful/src/attack2/explore/referee_band2_BV/`:
- `twoptr.py`, `walk.py`, `grid.py`, `sanity.py`, `examples.py`
- `EXPECTED.txt`
- `twoptr.out`, `walk_small.out`, `walk_rand.out`, `grid.out`, `sanity.out`
