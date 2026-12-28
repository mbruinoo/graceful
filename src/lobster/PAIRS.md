# Lobsters by pairs: neither pair rule holds (28 December 2026)

**Result.** Adding two equal things to a lobster does **not** keep what the smaller lobster could do, so this route to a
finite alphabet stops here. Brief: [`notes/briefs/2026-12-28_all_lobsters_pairs.md`](../../notes/briefs/2026-12-28_all_lobsters_pairs.md).

| Rule | Status | Smallest reason |
|---|---|---|
| R1, two equal branches with j ≥ 1 leaves, α-labellings | **Fails** for every j | one spine node: two branches → four destroys every α-labelling |
| R2, two bare leaves at a spine node, α | **Fails** at small leaf counts; no large threshold found or ruled out | 11 \| 0¹¹ \| 222 |
| R2, two more leaves on a branch, α | **Fails** at small sizes; no failure for ever found | 11 \| 1k \| 11, k = 0 … 7 (none found at 8 … 20) |
| two bare leaves, graceful labellings | **Fails**, still at k = 33 | 0^k \| 11, request (1, n−2) |
| two equal branches, graceful | **Fails** for 0 and 1 leaves with three already there; 2 leaves: see below | 22 \| 111 → 22 \| 11111 |

## Words

| Word | Meaning | Example |
|---|---|---|
| letter | what one spine node carries: the leaf counts of its branches, one digit each | `002` = two bare leaves and one leg of 2 nodes |
| word | letters along the spine, joined by `\|`; `-` = nothing there | `11\|0` = two spine nodes |
| bare leaf / non-bare branch | a branch with 0 leaves / with at least 1 | |
| request | the places (or numbers) asked of the first and last spine node | (p, q) |
| place | position 0, 1, 2, … on one of the two sides of an α-labelling | |
| "lost" | the smaller lobster meets the request, the larger cannot | |
| "any shift" | the larger may use p + x with x from 0 to the growth of that side, same for q: the weakest form tried | |
| "already c" | the node already carries c copies of the thing being added twice | |

## 1. One spine node: at most two neighbours may carry leaves

**Hand argument** (one writer, not refereed). Take a tree with a centre v, its neighbours, and leaves beyond them (one
spine node, diameter at most 4). In an α-labelling one side is exactly the K neighbours, so they sit on places
0 … K−1, and v sits on a place t of the other side, which has the places 0 … m (m = number of nodes two steps from v).

* The K edges at v have the sums t … t+K−1. The m other edges must take the sums 0 … t−1 and t+K … K+m−1.
* Sum 0, then 1, …, then t−1: by induction the node on place s can only make sum s with the neighbour on place 0,
  because the places below s have used their one edge.
* The same from the top: every place above t hangs on the neighbour on place K−1.

So every node two steps out hangs on the first or the last neighbour. **A tree of diameter at most 4 with three or more
non-leaf neighbours at its centre has no α-labelling.** This is very likely known (Rosa's 1967 obstruction for
diameter 4; not read by us). Conversely, all 399 words with at most two non-bare branches to 22 nodes have one, and none
of the 1,877 with more (**Observation**, `python3 one.py 22 6`).

![grandchildren hang on the first and last neighbour](../../figures/pairs_two_children.png)

![two legs have an alpha-labelling, four do not](../../figures/pairs_two_legs.png)

**Consequence for R1.** `jj` → `jjjj` (j ≥ 1) goes from having an α-labelling to having none. So R1 fails with every
size of branch, also when the letter already has such a pair, also with any shift, and four at a time.

## 2. What the scan showed (α)

Every word of 1 to 3 spine nodes to 13 nodes: 6,897 words, 141,135 rule cases, no search left undecided
(`python3 scan.py 13`, `python3 anal.py 13`). Cases are counted only when the smaller has an α-labelling.

| Rule, already c = 3 or more | cases | lose a request, same places | lose even with any shift |
|---|---|---|---|
| two bare leaves | 2,402 | 1,167 | 130 |
| two branches with 1 leaf | 118 | 118 | 116 |

With fewer copies every rule loses in most cases, often the whole α-labelling.

**Two bare leaves** get better as their number grows. To 17 nodes, lose even with any shift: 5,931 of 16,646 (c = 2),
382 of 3,111 (c = 5), 56 of 927 (c = 6) (`python3 bare.py 17`). In families the losses stop: `11|0^k|222` loses at
k = 4, 5, 7, 8, 10, 11 and no loss was found at 12 … 31 (`python3 afam.py`); `11|0^k|1111` at 5 and 9 only; with two
spine nodes none of the four families tried loses at all. The latest loss found anywhere is at c = 11. With larger arms
the searches run out of budget, so nothing says where a threshold would sit as the arms grow. The induction needs one
that does not depend on the arms. **Not decided.**

## 3. Graceful labellings instead of α

Far more requests survive, but not all (`gmet.cpp`, checked against brute force over all numberings on 11 small words).

* Every word to 11 nodes (27,276 cases; 59 trees have a request left undecided, never counted as a loss):
  `python3 gscan.py 11`. Most losses go away with a shift, not all.
* `0^k|11`: the request (1, n−2) is lost with any shift at k = 3, 5, 6, 9, 12, 17, 18, 21, 24, 29, 30, 33 (all k from 3
  to 33 tried; `LIM=45 python3 fam.py 11 $(seq 3 33)`). No sign of a last one.
* Three copies already there (`python3 gcopies.py`, to 24 nodes): j = 0 loses in 7 of 198 cases, j = 1 in 6 of 187.
  j = 2 (106 cases) and j = 3 (13 cases) lose nothing if p may stay or move by the growth; same numbers: 31 and 10
  lose. Small sample, no reason known: **not** a rule to build on yet.
* One spine node, `jj` → `jjjj` for j to 9: no loss with any shift (`python3 gfam.py`; the shift range is wide there,
  so this says little).
* Requests with a spine end on 0 only (`python3 zero.py 11`): fewer losses, still losses at c = 3.

## 4. The finite alphabet

Not reached. Without R1 the number of branches at a spine node stays unbounded. It is not bounded by α either once the
spine is longer: `1^k | 1^k` has an α-labelling for every k tried to 7 (30 nodes, probe, not in `run.sh`). How many
branches one node may carry depends on its neighbours and their bare leaves (`python3 howmany.py 18 2`, `18 3`); no
formula found. My guess "the two counts differ by at most 2" was wrong: `1111111|1111` has one.

## 5. Outside

Mishra and Panigrahi (Ars Combin. 81, 2006; our verified copy and
[`notes/literature_inner_25dec.md`](../../notes/literature_inner_25dec.md) §13.3) build lobsters with even numbers of
branches by the transfers of Hrnčiar and Haviar: graceful only, their own families, no statement that a chosen request
survives an added pair. Their Math. Bohemica 135 (2010) paper on the same theme: abstract only. Neither contains R1 or
R2 as far as read.

## 6. Code and tables

`sh src/lobster/pairs/run.sh` (about 30 minutes, 4 cores; solver `../solve.h`). Met-request tables in the scratch store:
`lobster/pairs/alpha.tsv.gz`, `lobster/pairs/graceful.tsv.gz`. Predictions written before the runs:
[`pairs/expected.md`](pairs/expected.md). Of them, "a shift repairs most failures" and "graceful with a free shift
nearly all" held only in part; "two equal branches hold once the node has two" was wrong.
