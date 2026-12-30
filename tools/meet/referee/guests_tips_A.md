# Referee A: tips on every end stretch (GUESTS.md, "Third part"), 29-30 Dec 2026

**Verdict: stands with a small repair.** The theorems as stated (tip at most 9/10 of its stretch) hold, resting on
Statement D. One sentence of the proof of the size bound is false.

## The repair

"m < 1.4 W and W ≤ ℓ/400 at worst, so 8m < 0.03 f". The second theorem of §43.10
([8B](../../../notes/proofs/long_arms_8_B_29dec.md) §7) allows W ≤ ℓ/100, not ℓ/400. There 8m can pass 0.1 f, so the
lemma's hypothesis g ≤ f − 8m does not follow from g ≤ 0.9 f.

*Smallest case:* height 2, end stretches f = ℓ, parent stretches W = ℓ/100 and, above it, W/4. An end stretch has
m = W/80 + W + W/4, so 8m = 10.1 W = 0.101 f, and f − 8m < 0.9 f.

*Repair:* the lemma holds for **g ≤ f − 6m** (with f ≥ 12m, true in every use). In row IV only r in [m, 2m] is needed,
since III already reaches g + f − 2m; then p2 = f − r − a and its free point, f − g − r − 2m from the rim when
a = g + m, is at least m. The binding condition is that II meets III: g + 3m ≤ f − 3m. With m ≤ 1.4 W ≤ 0.014 f,
g ≤ 0.9 f is enough. (Alternatively keep the lemma and ask g ≤ 8f/9.)

## What was pushed on

1. **Hypotheses on G.** Sufficient. G is never cut; its α-labelling can be turned inside out, so the joining node can be
   taken π deep or on place π as the block below or above needs. Conditions 1 and 3 read with tips are what the proofs
   use; 2, 4, 5 concern stretches only.
2. **The table.** Every edge recomputed from positions: halfway, free points m inside, (a), (c) right in all seven rows.
   (b) is widened from "a junction and its neighbour" to "two neighbours"; the joining rule uses only neighbourhood, and
   the F-G edge is exact in nodes. `lem.py`: every root place covered for m = 2..8, f = 12m..30m, at g ≤ f − 6m;
   at g ≤ f − 5m it is not.
3. **Only the two sets?** Yes for [8B] §§2.4-2.5 and 7.2, page twelve §3 and the top node §2: an end stretch enters by
   its sets and (a)-(d), and the composite's sets contain those used. Beyond the sets: the block count, the colour sum E
   and the cut rounding, all redone on the page and right. Three-piece cuts stay within 2 per block below in II, III
   and IV (in IV, G lies between p2 and p0 and adds no error). Top node: K ≤ 18·2^H + 1 is a safe over-count.
4. **Numbers.** 8K + 2E + 20 ≤ 2^H (24e + 2d + 80) and the top count are inside the new bounds.
5. **Own program** ([`tips_A/`](tips_A/), `sh tips_A/run.sh`): own rough rule, cuts, end places and test; reader B's piece
   labeller only proposes. Tips: stars joined at the centre or at a leaf on place 4, one node, lobster words with first
   node on place 4 up to about 9/10 of their stretch.
   * height 1: 56 trees right in the main run, 6 more with IV forced at the top (small tips), 2 with colour
     difference in the hundreds; 0 wrong.
   * height 2: 4 trees of 256,000 to 375,000 nodes right (the others ran out of time); 0 wrong.
   * controls: tip turned the wrong way, or one free end moved by one: 19 of 20 wrong; the twentieth is a turn that
     changes nothing for that tip.

**Limits.** Trees far below the theorem's sizes (margin 260 to 700 nodes), so the size bounds rest on the hand argument.
No whole tree of height 3, none with the top node of three branches. Draws that broke my own margin count (large stars
against a small margin) or found no root place were dropped. Statement D was not rerun.

**Own lead (not checked further).** The only thing the table needs of g is that II and III meet, g ≤ f − 6m. A second
tip arrangement covering the places between f − 3m and g + 3m would remove the 9/10 bound.
