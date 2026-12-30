# Referee A on `src/gracious/MOD8.md` (30 Dec 2026)

**Verdict: stands, with small repairs (wording).** No gap found in Lemma A or its corollary.

## The statement checked

*Definition (README 45).* T has m edges and is 2-coloured. f: nodes -> Z_k is k-gracious if the node numbers contain each remainder as often as 0..m do, and the lengths f(upper colour) - f(lower colour) as often as
1..m do. Which colour is upper does not matter (replace f by m - f and swap).

*Lemma A.* k >= 1, any parity; uv any edge of any tree (u, v may be leaves; a single edge is allowed); f a k-gracious labelling. Replacing uv by a path u, w1..w_2k, v gives a k-gracious tree, with f unchanged on old nodes.

*Corollary.* A smallest (by nodes) tree that is not k-gracious has no 2k consecutive nodes of degree 2. Removing them leaves a tree with at least two nodes, so there are no small cases to except.

*Sums.* Same for k-cordial (balance within 1: adding every element exactly twice to nodes and edges keeps it), and for Z2xZ4 and Z2^3 with k = 8.

## Proof, step by step

* The walk 0,0,1,-1,...,k-1,-(k-1): each remainder once at an upper place and once at a lower place; consecutive lengths are 0..2k-1, the closing one k-1 = 2k-1 mod k. So each remainder twice. Right.
* x = f(u) occurs at a place of u's colour; rotating a walk of even length keeps upper and lower. w_2k gets x and u's colour, so w_2k v has the old length of uv. Right.
* u to v stays an odd distance (2k+1), so no other node changes colour. Right. (This is why the count must be even.)
* Sum walk 0,0,1,1,...: consecutive sums 0..2k-2 and k-1. Right.

## My program (`work_mod8/ref.py`, written before reading `check_path8.py`)

| check | result |
|---|---|
| differences, k = 1..20, paths, stars and random trees of 2..9 nodes, both colours, up to 3 labellings each, every edge both ways, judged from the definition | 62,688 insertions, 0 failures |
| control: one new number changed | 61,536 of 61,536 rejected |
| differences, walk on its own, k <= 200 (all x for the count and end; all x below k = 60 for the lengths) | 0 failures |
| sums Z_k, k = 1..100, all x; whole cordial trees, k = 2..8 | 5,050 and 1,135 cases, 0 failures |
| sums Z8, Z2xZ4, Z2^3, 16 nodes, all 64 end pairs, by search | all possible |
| 8 nodes mod 8, differences, all end pairs and colours | possible exactly when f(u) != f(v) |
| 8 nodes, sums: Z8 / Z2xZ4 / Z2^3 | never / always / exactly when f(u) != f(v) |

The writer's `check_path8.py` also runs through. Section 2 of MOD8 is confirmed.

## Side claims

* **Section 3, leaves per node:** right. k leaves at one node, with each remainder once, give each length once, whatever the node's number (same for sums). So at most 7 at k = 8. The "sum is 8p = 0" remark is only
  about the zero-sum condition. The correction about 15 leaves of one colour is right.
* "More than 20 edges": GGH's check is of gracious, which implies k-gracious. Taken from our reading notes, not rechecked. The 3.1e6 figure agrees with README 46's formula (c = 7).
* **Section 4, two-leaf shape** (`work_mod8/sec4.py`): without repairs, **exhaustively** no 8-edge or 16-edge piece at up to three nodes labels for all cut numbers. The types are (branches at centre, leaves at cut
  roots) = (2, 2), (2, 1+1), (5, 1), (4, 2+2); each has a failing choice. They are the same for every m >= 7. So "none found" can be strengthened for no repairs.
  The 8-copy piece labels; shifting all numbers (and negating, for the other colour) gives every centre number, so the writer's single labelling suffices.
* **Not checked:** repairs; the 3-leaf and 4-leaf rows; the scan of 1,717 trees; the failing lists beyond their counts (58 lines, 23 NOT STARS).

## Small repairs

1. Section 1: "even places (tops) are i" is right only counting from 0, while the list is written c1..c2k. Say "c1, c3, ... are i (upper), c2, c4, ... are -i".
2. Section 4: the bold "has no piece of 8 or of 16 edges ..., repairs included" rests, with repairs, on step-limited searches except m = 7 with 8 edges. Say "none found" in the same sentence.
3. "Pieces up to 56 edges" (end of section 4) is a guess from the pattern (k-1)k; say so.

## Is it known?

Not found in LITERATURE.md, in `notes/public_work_survey_26dec.md` (no hit), or in three short web searches. GGH: per our notes (**passages of notes**, paper not reread) they detach long bare legs and prove caterpillars
for all k (Lemma 1); no inside-the-path insertion is noted there. Driscoll-Krop-Nguyen (arXiv 1604.02105, **grep of the text** for lemmas and paths): Lemmas 2.1, 2.2 and Hovey's 2.10; no path insertion seen.
Driscoll seven-cordial: **abstract**. Hovey 1991: **not read**. The device (a closed walk using everything twice) is short and may well be folklore.
