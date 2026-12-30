# Finishing with a reserve, asked only modulo k (30 Dec 2026)

**Observation: for a fixed k the reserve needed does not grow with the tree.** Set r leaves aside, number the rest,
then number the leaves so that node numbers and arc lengths are right **as remainders mod k** (the k-gracious
counts). On random trees from 60 to 4,000 nodes the r at which half of the trees finish is about **8, 14, 21, 28, 37**
for k = 11, 31, 63, 101, 151, at every size. It grows with k only, roughly like e·√k (the first-moment count) up to
k ≈ 150. The exact finish needs 50 and 87 leaves at 500 and 1,000 nodes ([exact scan](reserve_scan_27dec.md),
one core in ten). Sampled, one program; ladder of r in steps of about 15%.

So along k = m^(1/3), m^(1/2), m^(2/3) (m = edges) the reserve grows like the square root of k, that is like
m^(1/6), m^(1/4), m^(1/3), while k stays below a few hundred. **Near k = m nothing is settled**: the finisher gives
out before any obstruction shows.

![leaves set aside against tree size, mod k and exact](../figures/reserve_mod_k.png)

## Random trees, leaves as reserve: least r at which half the trees finish

| k \ nodes | 60 | 120 | 250 | 500 | 1000 | 2000 | 4000 |
|---|---|---|---|---|---|---|---|
| 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 5 | 4 | 4 | 4 | 5 | 5 | 3 | 5 |
| 11 | 8 | 8 | 6 | 8 | 8 | 8 | 8 |
| 31 | 14 | 14 | 14 | 14 | 14 | 14 | 14 |
| 63 |  | 21 | 21 | 21 | 21 | 21 | 21 |
| 101 |  | 28 | 28 | 28 | 28 | 28 | 28 |
| 151 |  |  | 43 | 37 | 37 | 37 | 37 |
| 201 |  |  | 56 | 56 | 56 | 56 | 56 |
| 301 |  |  |  | 130 | 150 | 150 | 130 |

(– : no r up to 0.6·n got there. 20 trees per cell, 0.5 s per finish. A blank: k > m.) The one-in-ten values are in
`src/reserve_mod_k/tables/scan.txt`.

**Large k is limited by the program.** With 8 s per finish instead of 0.5 s (10 trees per cell, `long.txt`):
half finish at about 37 to 43 leaves for k = 201 (not 56), at about 56 for k = m = 249 (not found before), more than
75 for k = 301 at 1,000 nodes, none of 10 for k = 499 with 98. So the values above from k ≈ 200 on are upper ends
of what this finisher reaches, not the least reserve.

**At k near m this is not a weaker question than the exact one.** The length here is x(top) − x(bottom), with its
sign, so an exact graceful numbering does not give it. At 250 nodes the exact finish needed 32 leaves, the mod-249
finish 56.

## Paths and other families

Half-finish r (reserve counted in nodes), k = 5 / 11 / 31, sizes 120 to 1,000:

| tree, reserve | k = 5 | k = 11 | k = 31 |
|---|---|---|---|
| random, pendant paths of 2 nodes | 4–6 | 8 | 14 |
| random, bare paths of 3 nodes | 6 | 9 | 16 (never at 120) |
| comb, leaves | 2–4 | | 14 |
| √n legs of √n nodes, pendant 2-paths | 4–6 | 8 | 14 |
| √n legs of √n nodes, bare 3-paths | 6 | 9 | 16 |
| √n legs of √n nodes, leaves | 2 | 5–6 | 16 at 500, else not found (only about √n leaves) |
| spider with legs of 2 nodes, 2-paths | 4–6 | | 21–24 |
| spider with legs of 3 nodes, leaves | 2 | | 21–49, never at 60 |

* **Combs and the √n spiders, the worst families of the exact scan, are ordinary here** (given paths as reserve for
  the spiders).
* Paths do as well as leaves for small k. At k = 101 pendant 2-paths often reach one in ten (24 to 43) but not half;
  that is probably the finisher (five columns per row), not tested with more time.
* Spiders with legs of 3 nodes are erratic with leaves (half not reached at k = 101 although one in ten is, at 24
  to 37). Not explained.

## What had to be done to get there

1. **Length 0 (mod k).** It needs two equal remainders on one arc. A finish can rarely supply it when each
   remainder is used about once, so for k > m/8 the core takes it early. Without this, nothing finished near k = m.
   It plays the part of the long lengths in the exact scan.
2. **Sum condition.** Σ lengths ≡ Σ (signed degree)·number (mod k). When the finish cannot change it (for leaves:
   even k), the core is thrown away and rebuilt (about half for even k; all k in the tables are odd: none).
3. **Core rule.** Nodes in random growth order; take the remainder whose node quota times length quota is largest,
   ties at random. Drawing with that weight instead was clearly worse (1 against 10 of 40 at r = 12, k = 30).
4. **Finisher.** Ejection chains over rows (piece, remainders). Plain swapping and the exact-cover repair of the
   exact scan were both much weaker for large k.

Every finished numbering is recounted from the whole tree before it is counted.

## Own lead: is the exact scan's reserve an artefact of its finisher?

**Observation: no sign of it, at these sizes.** Same loose cores (rule lfg), two finishers (`exact_ej.cpp`):

| nodes, leaves aside | 120, 22 | 120, 28 | 250, 32 | 250, 42 | 500, 50 | 500, 70 |
|---|---|---|---|---|---|---|
| exact-cover repair (row 350), 1 s | 5/40 | 28/40 | 1/40 | 28/40 | 3/30 | 17/30 |
| ejection chains, 1 s | 5/40 | 28/40 | 1/40 | 23/40 | 0/30 | 0/30 |

With 8 s the repair finisher got 1/20 at 250, 32 and 1/16 at 500, 50 (about the same as with 1 s). The exact and
mod-k cases differ here: mod k, more time moves the large-k threshold a lot.

## What this does and does not give

* For a two-stage labelling: remainders first cost a much smaller reserve than exact numbers, as long as k stays in
  the hundreds. The second stage (from remainders to exact numbers) was not touched, and nothing here says it is
  easier than the exact finish.
* A natural statement to try to prove: a random core plus C(k) reserve leaves (or short paths) can always be
  finished mod k. Large trees with few leaves per node are already covered by
  [the k-gracious theorem](proofs/step_B_30dec.md); this would be a different, much smaller, constant. Not attempted.
* Prior notes searched for this idea (LITERATURE.md, notes, ledger digest and helm log): only the exact scan and the
  repair ideas at the end of `src/gracious/STEP.md`. No new literature search.

## Reproducing

In `src/reserve_mod_k/`: `g++ -O2 -o modk modk.cpp`, then `TMAX=0.5 python3 scan.py 4 < jobs.txt` (about 30 min);
`long.txt`: `TMAX=8 ./modk leaf random N K R b 10 1`; `g++ -O2 -o exact_ej exact_ej.cpp`, `./exact_ej N R CORES 1`
(it takes reserve.cpp's code, copied in). Time limits are wall-clock, so counts move a little between runs.

## Expected, written before the first measurement

Mod k there is no "long length" (lengths wrap round), so the main blocker of the exact scan should vanish.
First moment: with r reserve leaves and k large, about (r!)^2 / k^r finishes, so they exist once r is a few times sqrt(k).
The greedy core also needs about that many free numbers at its end. So: least reserve about c·sqrt(k) (perhaps
sqrt(k·log m)), flat in m for fixed k; at k = m about sqrt(m·log m), below the exact scan's m^(2/3). For k below
about 10 a small constant. Paths behave like leaves.

How it did: flat in m for fixed k, and about e·sqrt(k), held up to k ≈ 150. The k = m prediction (below the exact
scan's reserve) failed or is out of the finisher's reach: 56 leaves at k = m = 249 against 32 exact. Paths like
leaves: held for small k, not at k = 101.

## Words

| word | plain meaning | example |
|---|---|---|
| reserve, r | the leaves (or short paths) set aside; r counts their nodes | five leaves |
| core | the rest of the tree, numbered first | the other nodes |
| finish mod k | number the reserve so that each remainder mod k is used on as many nodes as in 0..m, and on as many arcs as in 1..m | k = 3, m = 5: nodes two of each remainder; arcs 2, 2, 1 for remainders 1, 2, 0 |
| class | one remainder mod k | 4 mod 11 |
