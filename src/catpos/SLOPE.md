# A′ with slope 0.26

25 Dec 2026. Writer's file for the brief [A′ with a smaller slope](../../notes/briefs/2026-12-25_aprime_slope.md).

**Result.** The slope of [Theorem A′](../../notes/proofs/aprime_24dec.md) goes down from 0.32 to 0.26. The base closes completely, and the hand part is the old one with new sizes.

> **Statement A′-26.** *Let w be a word without 0 0 0, with n ≥ 27 nodes, and let G be the size of the side of its last spine node. For p = 0 or 1 and every place q with*
>
> **μ(n) ≤ q ≤ G − 1, μ(n) = ⌊26n/100⌋ − 3,**
>
> *there is an α-labelling with the first spine node on place p and the last one on place q, unless the parity rule (aprime §2) excludes it. For 17 to 38 nodes the same holds for every q ≥ 4.*

*Added by the helm, 25 Dec 2026:* **Proved**, with a computer-checked base. Referee A: stands, no repair ([report](../../tools/meet/referee/slope_A.md)); reader B's proof of record, whose check passes: [`aprime26_25dec.md`](../../notes/proofs/aprime26_25dec.md). The status words below are the writer's, as written before those two.

Status: **Conjecture** until it has its referee and its reader. The argument is complete: computation at 17 to 84 nodes, by hand from 85 on. One program lineage for the base. No novelty claim.

![promised places before and now, and one tree](../../figures/slope26.png)

*Script [`slope26.py`](../figs/slope26.py); it tests the labelling it draws.*

| Claim | Status |
|---|---|
| A′-26 for 27 to 107 nodes, every word | **Observation**, complete (§3); 85 to 107 is a cross-check |
| Tail Lemma at 28 to 35 nodes | **Observation**, complete: 13,305,134 allowed demands, 0 open |
| A′-26 for all n | complete argument, not refereed: **Conjecture** |
| q ≥ 3 instead of q ≥ 4, all sizes from 17 on | **Fails**: 0 0 1 0 0 1 1 1 1 1 0 (17 nodes), p = 0, q = 3, by complete search. Seven such words at 17 to 25 nodes; from 26 on some are still not found, not shown impossible |
| A′ with slope 0.25, 0.24 or 7/30 | open; for 0.24 the hand part and the Tail Lemma went through, the base needs more labellings (§5) |

Words and notation are those of [aprime_24dec.md](../../notes/proofs/aprime_24dec.md) (word, step, side, place, demand, free, kinds A, C, Z, E, family F, T1 to T3). New ones are at the end.

## 1. What changes in the hand part

The threshold enters aprime §3 to §5 only through (M1) to (M4) and through the sizes of the pieces. Let **27** be the shortest piece allowed (before: 24); it is the first size with ⌊26m/100⌋ − 3 = 4.

* **(M1)** μ(a + b) ≥ μ(a) + μ(b) + 3: true for every slope. *The constant 3 cannot be lowered in this argument:* the main cut with c = 1 needs P − μ − μ ≥ (q − 1) − μ(n) + 3 ≥ 2.
* **(M2)** If Q ≥ (m − 1)/3 and m ≥ 27, then Q − μ(m) ≥ 3, as (m − 1)/3 − 0.26m + 3 = 0.0733m + 2.67 ≥ 3.
* **(M3)** If P ≥ (m − 1)/2 and m ≥ 27, then P − 7 ≥ μ(m), as 0.24m − 4.5 ≥ 0 from m = 19 on.
* **(M4)** μ(27) = 4, and **μ(n) ≥ 19 for n ≥ 85**.

| place in aprime | before | now | why |
|---|---|---|---|
| I(n) is carried | from 24 nodes | from 27 | M0 = 27 |
| §5.1, Case 1 | \|y\| ≥ 26 | \|y\| ≥ 29 | the only move that shortens y takes 2 nodes |
| §5.1, x long enough | q ≥ 18, G_x ≥ 17, \|x\| ≥ 25 | q ≥ 19, G_x ≥ 18, \|x\| ≥ (3·18 − 1)/2, so \|x\| ≥ 27 | needs q ≥ 19, so n ≥ 85. In kinds C and Z, and after the moves that shorten x, x is 1^i, 0 1^i or 0 0 1^i with i ≥ 16, so at least 32 nodes |
| §5.2, Case 2 | \|y₀\| ≤ 25, cut k last with \|y\| ≥ 25, then 25 to 28 | \|y₀\| ≤ 28, cut k last with \|y\| ≥ 28, then 28 to 31 | |
| §5.2, T1 | y′ ≤ 29; y″ = 1 0 1^j ≤ 31 | y′ ≤ 32; y″ ≤ 33 | y = 1^j or shorter by the bare step |
| §5.2, T2 | y = 0 1^j ≤ 27, y′ ≤ 31 | y ≤ 31 (odd), y′ ≤ 35 | |
| §5.2, T3 | y = 1^j 0 0 ≤ 28, y′ ≤ 32 | y ≤ 30 (even), y′ ≤ 34 | |
| \|x\| in Case 2 | ≥ 34 | ≥ 50 | 85 − 35 |
| §3, Tail Lemma | 25 to 29, and 30 to 32 with steps 5 to L − 2 leafed | **28 to 32, and 33 to 35 with steps 5 to L − 2 leafed** | the sizes above |

Everything else in §5 (the range of d, the three parity cases, family F) uses only (M1), (M2) and "not extreme", and stands word for word.

**No two-level statement is needed.** The pieces have at least 27 nodes and are asked for the same μ; the base proves this μ from 27 nodes on.

**Read literally by a program** ([`recipe.py`](slope/recipe.py), reader B's program with the sizes as parameters): it makes the cut the text names and tests every size, every inequality and both parities.

| demands | sizes | result |
|---|---|---|
| all words with at most 2 bare steps, every q | 85 to 88 | 99,232, no failure |
| random words | 85 to 130 | 25,944, no failure |
| words with long leafed ends, every q | 85 to 110 | 163,894, no failure; every branch of the text occurs |

## 2. Why the base got cheap

1. **Exact tables to 32 nodes** ([`tables.cpp`](slope/tables.cpp), [`patch.cpp`](slope/patch.cpp)) instead of 25. "Not found" is never used as "impossible".
2. **Guaranteed places** ([`gen.h`](slope/gen.h)). For all free words with the same two side sizes and the same end letters, keep the pairs (p, q) that *every* one of them has. To 32 nodes: the intersection of the tables. Above: found by the same walk. The old walk knew only A′ about the unread rest.
3. **More than needed at small sizes.** q ≥ 4 is settled for every word to 38 nodes. This removes most of the work above: at 44 nodes 172,767 words were left before, none after.
4. **Another search** ([`ext.h`](slope/ext.h), idea of `tail_second.cpp`): always make the smallest or the largest missing sum. About 1 ms for a word, where the search along the spine takes about 70 ms (33 nodes).

## 3. The base

All sums are 128-bit sets, or 64-bit sets in a type that refuses words above 62 nodes; words have 128 bits. Every labelling found by search is tested from the definition (`verify` in [`core.h`](slope/core.h), with ordinary sets).

| what | how | result |
|---|---|---|
| tables | against complete search at 2 to 14 nodes | 18,220 pairs: 0 wrong, 2 missing (harmless) |
| 17 to 32 nodes, p ≤ 1, q ≥ 4, every word | tables, the rest searched (`patch`) | 0 open |
| 33 to 38, p ≤ 1, q ≥ 4, every word | one cut; what is left is listed and labelled | 3,274,194 labelled, 0 open |
| 39 to 84, p ≤ 1, q ≥ μ(n), every word | the same | 8,380,452 labelled, 0 open. 42 nodes: 1; 45: 138,475; 46: 389,518; 48: 234,996; 49: 342,225; 52: 249,736; 53: 1,447,704; 57: 2,171,784; 61: 3,406,012; 83: 1 (family F) |
| 85 to 107, cross-check | the same | one demand left at each of 85, 91, 93, 99, 101, 107 nodes; labelled, 0 open |
| words that are not free, 33 to 107; kinds C, Z, E, 27 to 107 | joins inside the class, or one cut ([`rest.cpp`](slope/rest.cpp)) | 14,074 allowed demands above 32 nodes or of kinds C, Z, E; 12 left, all labelled |
| Tail Lemma | [`tails.cpp`](slope/tails.cpp) | 13,305,134 allowed demands, 0 open |

Sizes not named have nothing left after one cut.

**How the walk works.** For one demand and given side sizes and end letters, read the word from the first step. Before each letter ask: does a cut here work whatever the rest is, given that its first letter is this one? "Whatever": the guaranteed places for the rest, if it is free; the at most nine rests that are not free are checked one by one. Free beginnings may be merged into their type at any length, since the guaranteed places hold for all of them. A demand that does not close is handed to [`list.cpp`](slope/list.cpp), which writes down every word that no single cut settles.

**Check of the walk and the lister** ([`check.cpp`](slope/check.cpp)): plain enumeration of every word, every allowed demand, every cut.

| nodes | words | allowed demands | without a cut, by enumeration | in the list |
|---|---|---|---|---|
| 33 | 234,813 | 5,924,729 | 39,753 | the same 39,753 |
| 34 | 344,136 | 9,026,876 | 79,926 | the same |
| 35 | 504,355 | 13,736,148 | 163,896 | the same |
| 36 | 739,169 | 20,868,650 | 335,165 | the same |
| 39, 40 | 5,736,961 | 148,166,353 | 0 | 0 |
| 42 | 7,324,621 | 206,796,394 | 1 | the same |
| 45 | 23,057,166 | 674,031,145 | 138,475 | the same |
| 54 to 84, 60,000 random words each | 1,860,000 | 72,104,462 | 84 (words can repeat) | all in the list |

## 4. Expected and actual

[Written before the runs](slope/expected.md): hand part from about 89 nodes, base closes, 10⁵ to 10⁷ words to label, no impossible demand at q ≥ 4. *Actual:* hand part from 85; 11.7 million demands labelled, 3.3 million of them for the extra q ≥ 4 up to 38 nodes; no impossible demand. *Wrong:* I expected q = 3 to fail once per size; it fails at 17, 19, 20, 21, 23, 24 and 25 nodes, not at 18, 22 or 26. The seven words are in the table's gaps and were settled by complete search.

*Dead ends.* Larger tables alone did not help until the entries p ≤ 1, q ≥ 4 were completed (at 33 nodes 390 open types instead of 28). Labelling with the old search would have taken about a day.

## 5. Lead: any slope 7/M0

The slope is tied to the shortest piece M0 only: ⌊s·M0⌋ − 3 = 4, so s ≥ 7/M0. What has been run for smaller slopes:

| slope | M0 | by hand from | Tail Lemma | hand part by program | open types after one cut |
|---|---|---|---|---|---|
| 0.26 | 27 | 85 | 28 to 35: 0 open | above | none left |
| 0.25 | 28 | not run | not run | not run | last ones at 71 nodes, then only F; run to 110 |
| 0.24 or 7/30 | 30 | 105 | 31 to 38: 45,936,038 demands, 0 open | 110,019 demands at 105 to 160 (0.24 only), no failure | last ones at 78 nodes (7/30), then only F; run to 125 |
| 0.22 | 32 | 119 | 33 to 40: 104,471,824 demands, 0 open | 12,844 at 119 to 170, no failure | not run far enough |
| 0.20 | 35 | 140 | not run | 13,043 at 140 to 200, no failure | not run far enough |

"Only F": one or two demands at some odd sizes, the words of family F. So nothing speaks against any slope of this list; what it costs is the number of words to label. The natural guess behind it is that **q ≥ 4 is enough at every size** (true for every word at 17 to 38 nodes; not tested beyond). Then every positive slope could be reached this way.

## 6. Where to attack, and what is not checked

* **One program lineage** for the base. The Tail Lemma has its second program (`tail_second.cpp`, unchanged) only at 28 and 29 nodes: 980,372 and 1,488,169 allowed demands, all met, the same counts as mine. It was not run at 30 to 35 nodes; from 30 on it keeps only words leafed from step 5, so that filter must be moved to 33 first. The search in `ext.h` uses the same idea as that program.
* The base numbers above 32 nodes rest on "guaranteed places": wrong if two words of one type with different parity behaviour are merged. Only *free* words are merged, and those are never excluded. The enumeration at 33 to 45 nodes tests this.
* T1 to T3 with the new sizes: the table in §1 is a hand argument, one reader (me), and one reading by program.
* The labellings are not stored, only counted. The leftover lists are.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| M0 | the fewest nodes a piece may have in the hand part | 27 |
| type | number of nodes, the two side sizes, first and last letter of a word | 45 nodes, sides 23 and 22, begins and ends with a leafed node |
| guaranteed place | a pair (p, q) that every free word of a type can take | first on 0, last on 8 for all words of a type |
| left | not settled by one cut into known pieces, so a labelling was searched | 138,475 at 45 nodes |

## Commands

```sh
cd src/catpos/slope && mkdir -p /tmp/s && for p in tables patch region list settle rest tails check; do g++ -O3 -march=native -std=c++17 -fopenmp -o /tmp/s/$p $p.cpp; done; B=/tmp/s; mkdir -p $B/f $B/b
$B/tables 32 300 2 $B/T32; $B/patch $B/T32 15 30 3 3 $B/P30; $B/patch $B/P30 31 32 2 4 $B/P32          # 15 minutes on 4 cores; or: tools/scratch/scratch.py get catpos/slope/pairs32.bin.gz
$B/tails $B/P32 27; export FLAT=38
FULL=38 $B/region $B/P32 38 $B/f/G 600 > $B/r; grep ^TYPE $B/r | sort -u > $B/f/types; ln -s $B/P32 $B/f/P; KEEP=1 sh base.sh $B $B/f 33 38      # 7 minutes
FULL=50 $B/region $B/P32 107 $B/b/G 600 > $B/r; grep ^TYPE $B/r | sort -u | awk '$2>38' > $B/b/types; ln -s $B/P32 $B/b/P; KEEP=1 sh base.sh $B $B/b 39 107      # about 50 minutes
$B/rest $B/P32 $B/b/G 107 > $B/rest; $B/settle $B/rest
$B/check $B/P32 $B/f/G $B/f 33 36; $B/check $B/P32 $B/b/G $B/b 42 42; $B/check $B/P32 $B/b/G $B/b 54 84 60000
python3 recipe.py few 85 88; python3 recipe.py 1500 85 130 1; python3 recipe.py ends 2500 85 110 1       # CA, CB, M0 for other slopes
```

**Tables** in the scratch store: `catpos/slope/pairs32.bin.gz` (all pairs found, every word to 32 nodes) and `catpos/slope/left26.txt.gz` (the 11,654,646 leftover demands at 33 to 84 nodes: word, p, q).
