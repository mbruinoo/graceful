# Repairs: no fixed number of edges is enough for typical labellings, and half of all leaf moves cannot be repaired with leaves alone

Brief: [`notes/briefs/2026-12-23_repair.md`](../../notes/briefs/2026-12-23_repair.md). It follows [`src/jump0`](../jump0/WRITEUP.md) and corrects its §4.

**What was found.**

1. **The least [repair](../../GLOSSARY.md#repair) grows with the number of nodes, slowly.** Hang a random leaf of a random graceful labelling on another node. The share of such moves that can be repaired with at most K edges falls like
   1/n: it is about 1.5/n, 6/n and 20/n for K = 1, 2, 3 (every possible repair tried, 12 to 90 nodes). So no fixed K serves typical labellings. This meets the brief's first condition for ending the attempt.
   The "about 10 edges at every size" of `src/jump0` came from a search that does not look for the shortest repair.
2. **[The parity rule for repairs](../../GLOSSARY.md#parity-rule-for-repairs).** Let leaf x move from node q to node p. If the numbers of p and q differ by an odd number, then a node with an even number of edges must change its number. Leaves alone never do it,
   however many are used. The argument is three lines (§2). Check: 0 of 15,061 odd moves repaired by leaves alone, against 5,979 of 14,381 even ones.
3. **Repairs of moderate size do exist, for nearly every leaf move, if the labelling is mixed.** On 12 labellings of 8 random trees at 30 to 80 nodes (4 of them deliberately bad by the first measure of §4) *every* leaf move was tried: 9,033 of 9,034 were repaired within 1 or 2 seconds.
4. **Labellings with a gap under all arcs resist.** For the same trees at 40 nodes, 26% of the leaf moves stay unrepaired in half a second when the labelling is an α-labelling, 13% when 1 to 4 edges miss the best gap, 4% when 5 or more do.
5. **No property P was found that survives long walks.** Random leaf moves, each repaired, failed about once in 25 steps at 50 nodes and once in 12 at 100, within 3 and 4 seconds. The share does not rise with n.

**Status.** Items 1, 3, 4, 5 are **Observations** on samples; "grows without bound" in item 1 is an extrapolation with a count behind it (§1), not a theorem. Item 2 has an argument written here and no referee yet, so it is not marked Proved.
The parity fact it rests on is known (see §2). Nothing here settles the Graceful Tree Conjecture.

![a leaf move that needs a node with two edges to move](../../figures/gloss_repair_parity.png)

From [`INTUITION.md`](../../INTUITION.md) this uses the line, the brackets and piece 3 (sliding).

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| S, T, x, q, p | T is S with leaf x taken off node q and hung on node p | [picture](../../figures/gloss_repair_parity.png) |
| labelling | a graceful labelling; v is the node on 0 | [picture](../../GLOSSARY.md#graceful-labelling) |
| repair of size K | K edges of the labelling of S are elsewhere in the labelling of T. The new edge of x counts | 3 in [this picture](../../figures/gloss_repair.png) |
| random labelling | edges placed longest first, each at a random position that joins two pieces (Kotzig 1984, Theorem 5: never stuck). Not uniform over all labellings | — |
| missing length | the length the edge of x had before the move | 2 in the picture above |
| odd move | the numbers of p and q differ by an odd number | q on 2, p on 5 |
| u | the least number of edges that do not pass over one common gap. u = 0 is an [α-labelling](../../GLOSSARY.md#alpha-labelling) | — |
| closed chain | nodes that pass their numbers round in a circle | three nodes on 2, 5, 6 going to 5, 6, 2 |

## 1. The 1/n law

[`cover_all.cpp`](cover_all.cpp) tries every choice of K lengths and every new place for them. Share of leaf moves repaired with at most K edges, and in brackets share × n ([table](tables/cover.txt)):

| nodes | K = 1 | K = 2 | K = 3 |
|---|---|---|---|
| 12 | 0.130 (1.6) | 0.456 (5.5) | 0.822 (9.9) |
| 16 | 0.108 (1.7) | 0.362 (5.8) | 0.726 (11.6) |
| 24 | 0.067 (1.6) | 0.252 (6.0) | 0.597 (14.3) |
| 32 | 0.039 (1.2) | 0.116 (3.7) | 0.322 (10.3) |
| 48 | 0.028 (1.3) | 0.115 (5.5) | — |
| 90 | 0.012 (1.1) | 0.045 (4.1) | — |

The labellings per size are 60, 40, 10, 5, 20 and 3 (a second run at 24 nodes, 80 labellings: 0.062 and 0.226). K = 3 is measured only to 32 nodes on several labellings (one labelling at 44 nodes gave 0.60), and is still flattening there; the K = 3 constant 20 is read from −n·ln(1 − share), which is 21, 21, 22, 12 at 12, 16, 24, 32.
With leaves only ([`cover.cpp`](cover.cpp)) share × n is 0.5, 1.1, 2.0 to 2.5, 3.4 to 5 for K = 1 to 4 and stays there from 20 to 400 nodes.

*Why (a count, not an argument).* Let K leaves deal their numbers out again. x is given, so the others can be chosen in about n^(K−1) ways, and K lengths must fit, each with chance about 1/n. That leaves C/n repairs, with C growing
fast in K. `src/jump0` §4 forgot that x is given and wrote "no n in it". If C grows about four- to fivefold per step, half of the moves need K of about 4 at 50 nodes and 6 at 1,000. That is an extrapolation; no exact value beyond 90 nodes was measured.

**Consequence for an induction.** "At most K edges" would have to become "at most about log n edges", or the labellings would have to be special. Zigzags of caterpillars, the most regular labellings at hand, follow the same law with smaller constants.

## 2. The parity rule

**Statement.** L is a graceful labelling of S, L′ one of T = S − xq + xp, both on n nodes. If L(p) − L(q) is odd, some node with an even number of edges in T has different numbers in L and L′.

**Argument.** In every graceful labelling the sum of (edges at y) × (number of y) over all nodes y has the parity of n(n−1)/2, because |a − b| and a + b have the same parity and the lengths add up to n(n−1)/2. So Σ deg_S·L and
Σ deg_T·L′ have the same parity. Going from S to T with L unchanged adds L(p) − L(q). Hence Σ deg_T·(L′ − L) has the parity of L(p) − L(q). If only nodes of odd degree in T changed numbers, this sum would have the parity of
Σ (L′ − L) = 0, as the same numbers are dealt out again.

* *Leaves only.* If p is an inner node, all leaves of S are leaves of T, so leaves alone cannot repair an odd move. The runs agree: 0 of 15,061 ([table](tables/parity.txt)). If p is itself a leaf it gets two edges, and may be the node that moves.
* *An obstacle to local repair.* If all nodes of S have an odd number of edges, p and q are the only nodes of T with an even number. In an odd move p or q itself must then get a new number.
* *Credit.* The parity fact is Younso's (p. 53, in [`notes/reusable_lemmas.md`](../../notes/reusable_lemmas.md)) and, modulo 2, Brinkmann et al.'s Theorem 1.1 ([`note_root_positions`](../../notes/note_root_positions/CHANGES.md)). For its use on repairs our notes had nothing; I did not search the literature for that, and claim no novelty.

## 3. What found repairs look like

[`all_moves.cpp`](all_moves.cpp), [table](tables/parity.txt); every leaf move of random labellings at 40 and 80 nodes. These are repairs a search finds, not the shortest.

* 8.6 to 9.3 edges change; 8 to 8.5 nodes get new numbers, of which 1.2 to 2.1 are inner nodes.
* The nodes form 1.6 to 1.7 closed chains; the largest holds 78% of them. In 23 to 31% two nodes simply trade numbers. So these are mostly one long chain, not Dumas's switches (two rows trading their middle nodes).
* They reach over 0.54 to 0.68 of the line. They are few edges, but not a local change.
* The search work rises with the missing length: at 100 nodes the median is 12,000 steps for the shortest tenth, 214,000 at 0.8 n and 3,200,000 above 0.9 n, where 6 of 13 were not found in 2 seconds ([table](tables/bylen.txt)).
* The one unrepaired move of 9,034 (30 nodes, missing length above 0.8 n) also resisted 10 seconds. Whether it has a repair at all is open.

## 4. What makes a labelling repairable

| candidate P | what happened |
|---|---|
| high share of moves repaired by 3 leaves | **Fails** as a measure: pushed down to 0.2 to 0.65 of its mean on 8 trees, the labellings were as easy as before (160 of 160 random moves; [table](tables/spread.txt)) |
| many leaves that could sit on the other side of their neighbour | does not separate: 0.29 for hard zigzags, 0.35 for an easy random labelling |
| many leaves | not enough: zigzags at 40 nodes resist at every leaf share from 5% to 72% |
| many edges missing the best gap (u) | separates best, below |

28 labellings of 4 trees at 40 nodes, built with different u ([table](tables/by_u.txt)), half a second per move:

| u | labellings | not repaired | of these with a missing length of 0.4 n to 0.8 n |
|---|---|---|---|
| 0 | 8 | 166 of 634, 26% | 72 of 252, 29% |
| 1 to 4 | 10 | 203 of 1,569, 13% | 43 of 549, 8% |
| 5 or more | 10 | 156 of 3,623, 4% | 20 of 1,413, 1% |

Exact and nearly unlimited, at small sizes ([`by_gap.cpp`](by_gap.cpp), [table](tables/by_gap.txt)): at 11 nodes (every 5th labelling) a least repair of 6 or more is needed in 1.3% of moves for u = 0 and 0.7, 0.5, 0.25% for u = 1, 2, 3. The means hardly differ, 2.52 against 2.37.
At 12 nodes (every 200th labelling) the order is the same, except u = 4, which has only 390 moves.
So u matters in the tail. Shaking does not help: after 60 re-labellings of the same zigzag it was still an α-labelling and as hard.

This runs against the rest of the notebook, where α-labellings are the good ones for joining trees. For repairs they are the bad ones.

**Is it kept?** [`long.cpp`](long.cpp): 61 moves not repaired in 1,500 to 1,750 steps at 50 nodes (3 s each), 61 in 700 to 800 at 100 nodes (4 s each) ([50](tables/walk50.txt), [100](tables/walk100.txt)). The sizes of the repairs and the K = 3 share did not drift.
The brief asked for more than 95% with the share rising; it is 96% and 92%, with a time limit in it.

## 5. Growing from n to n + 1

The new length n fits only between 0 and n, so a neighbour of the node on 0 has to change. Exact, all labellings, v free ([`grow_exact.cpp`](grow_exact.cpp)): on average 0.47, 0.47, 0.84, 0.93, 1.21, 1.31 and 1.56 edges go elsewhere at 5 to 11 nodes (11: every 20th labelling), at most 6 ([table](tables/grow.txt)).
At 5 to 10 nodes every larger tree has a labelled smaller tree that needs none. For larger sizes ([`cover_grow.cpp`](cover_grow.cpp)) share × n is about 2.2 to 2.5, 3 to 4 and 6 to 9 for K = 0, 1, 2 at 16 to 36 nodes: the 1/n law again.
My search for growth steps stalls near 30 nodes. It moves single nodes, while the small exact repairs move whole edges with branches on them; I take the stall as a fault of the search.

## 6. The literature

* **Adamaszek, Allen, Grosu, Hladký** ([arXiv:1608.01577](https://arxiv.org/abs/1608.01577)). One pass through the tree; each node gets a random allowed number from an interval given in advance. The proof keeps the unused numbers and lengths evenly spread. Nothing is ever changed again.
  It stops at zero spare numbers because near the end too few numbers and lengths are left for an allowed choice to exist. In §5.1 they suggest adding the absorbing method. In §5.2 they do not count their theorem as strong evidence for the conjecture.
* **Dumas** ([`notes/papers_read_7.md`](../../notes/papers_read_7.md) §A) does have a last step, but with pieces reserved *before* the random part (at least n/a hanging paths of 2 nodes). The 1/n law says why a reserve is needed: a typical labelling does not hold a short repair for a given demand.
* **Fang** ([arXiv:1003.3045](https://arxiv.org/abs/1003.3045)): from search summaries only, a mix of backtracking and hill-climbing with a tabu list for trees to 35 nodes. No repair after changing the tree was mentioned. Two searches in all; Horton's paper was not opened.

## 7. Strongest statement, and what is missing

> **Slow repair (Conjecture, weak evidence).** *For a random labelling drawn longest edge first and a random leaf move, the least repair is with high probability larger than any fixed K, and smaller than C·log n.*
> Evidence: §1 for the first half, to 90 nodes for K ≤ 2; the searches of `src/jump0` to 1,000 nodes for the second.

**Missing for an induction:** a property that a labelling can be *built* to have and that a repair keeps. "Typical" does not do it. Two leads:

1. *A reserve.* Labellings that carry a planned set of nodes able to answer every demand, as in Dumas. By the parity rule the reserve must contain nodes with an even number of edges; hanging paths of 2 nodes do, leaves do not.
2. *Grow by edges with branches.* The exact numbers of §5 are the smallest seen here, and re-hanging branches is not what my search does.

Smallest failures: a leaf move whose T has no labelling with v on 0 occurs at 7 nodes, the smallest size run (50 of 2,710 moves), and gets rarer (368 of 859,120 at 10). The zigzag of a path at 40 nodes: 25 of 27 tried moves of its long-edge leaf not repaired in 1 second.

## 8. Checks

* `cover_all` against `by_gap` (no shared code; the second weighs every labelling by its chance of being drawn): with T = S left out, K = 1, 2, 3 at 8 nodes 0.256, 0.621, 0.885 against 0.256, 0.624, 0.887 from 3,000 draws. Also at 9 and 10 nodes, within 0.004.
* Every labelling found by a search is checked from the definition. Guesses, several wrong: [`expected.md`](expected.md).

## 9. Not checked

* The least repair at large n; K = 3 beyond 32 nodes on more than one labelling; K = 4 beyond 16.
* Whether unrepaired moves have no repair or were only missed. All shares in items 4 and 5 depend on the time limit.
* The scarce trees (README §38) were not studied again. Only 4 trees in the table of §4.
* Labellings with a built-in reserve were not tried. No Lean, no referee.

## 10. Commands

```sh
cd src/repair; mkdir -p out; for p in cover cover_all cover_grow long spread bylen all_moves; do g++ -O3 -march=native -std=c++17 -o out/$p $p.cpp; done
for p in by_gap grow_exact; do g++ -O3 -march=native -std=c++17 -fopenmp -o out/$p $p.cpp; done
out/cover_all 24 3 10 1; out/cover random 60 5 20 7; out/by_gap 11 5; out/grow_exact 10
out/all_moves 40 11 0 1 40; STAIR=0.5 out/all_moves 40 21 0 1 50      # nodes, seed, push, seconds per move, seconds in all
out/long walk 50 100000 3 2 250; out/bylen 100 25 1 2; out/cover_grow 24 2 40 1; out/spread 40 5 1 60 300
g++ -O3 -march=native -std=c++17 -o out/pieces ../jump0/pieces.cpp    # labellings with larger u: MINCUT=10 DUMP=1 out/pieces cat 40 1 1 8 2, then LAB=file out/all_moves
```
