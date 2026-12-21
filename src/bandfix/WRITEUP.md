# Repairing one band: the rule, a normal form, and why greedy fails

**Result.** (1) The repair step of a two-leaf move now has an exact rule, the T2 of a one-band line: a leaf on v at
gap g repairs a line with length D doubled and M missing (D < M) iff the shadow of g is **the band plus the k
longest brackets** and v sits at distance n − k; the band-making step has the matching rule (the shadow is **a sorted
top set with a hole**, and the hole becomes the band). Both are short sorted-matching arguments (written, not
refereed), checked against brute force on every insert of every one-band line on n ≤ 11 dots (1,683,185,328 inserts at
n = 11) and every insert of every graceful line on n ≤ 12, 0 disagreements. (2) With these rules a normal form for
two-leaf moves survives: **put the leaf one dot short of where T2 wants it, then repair with the smallest possible new
bracket.** Graceful inserts plus this single explicit move build every tree on n ≤ 16 dots (19,320 of 19,320 at 16);
the mirror move "one dot too far" does the same. **Observation (all trees on n ≤ 16, both moves).**
This is more than the earlier "one band at the halfway line" (checked to 14) and much narrower: the band always has
width 1 and is always the row the shadow vacates at its foot. (3) No search-free walk was found. A band that is allowed to
persist lets a two-step-lookahead greedy get within about one dot of the end at 30 dots, but it still finishes only 4 of 20
random trees at 30 dots and about 1 of 20 at 50; **Fails** as a search-free rule (§4).

Everything here is in `src/bandfix/`; commands in §6. Nothing here is refereed.

## 1. Setting and the sorted-matching lemma

A line on n dots has its n − 1 brackets in rows (lengths). A *one-band line* has lengths 1..n−1 except that D is
doubled and M is missing. If D < M it is a **down band**: rows D+1..M are shifted down one, i.e. the band brackets are
one of the two D's and every bracket of length D+1..M−1 (M − D brackets). If D > M it is an **up band** (rows M..D−1
shifted up; band = lengths M+1..D−1 and one of the two D's). Insert at gap g: the brackets over g (the *shadow*) grow by
one, the new bracket has length e = distance from the new slot to v.

**Lemma (sorted matching).** List the old brackets by length, ties with a shadowed bracket above an unshadowed one:
ℓ_1 ≤ … ≤ ℓ_{n−1}. Then the new lengths ℓ_i + c_i (c_i = 1 iff shadowed) are still in nondecreasing order. So the
insert produces a prescribed length multiset T (with e removed, sorted as t_1 ≤ … ≤ t_{n−1}) iff
c_i = t_i − ℓ_i ∈ {0, 1} for every rank i, and the shadow is then forced rank by rank.

*Argument.* If ℓ_a < ℓ_b then ℓ_a + c_a ≤ ℓ_a + 1 ≤ ℓ_b ≤ ℓ_b + c_b; ties are ordered by c. So sorting is preserved,
and the i-th smallest new length is the new length of the i-th smallest old bracket. ∎

Every rule below is this lemma with a particular old and new multiset plugged in. In triangle words (the *offset
rule*, item B3): give each bracket the offset o_i = ℓ_i − i (a graceful line has all offsets 0, a down band is a run of
−1, an up band a run of +1). Let r be the rank of the new bracket. Rows below r: a shadowed row gains +1, an unshadowed
row keeps its offset. Rows at or above r: a shadowed row keeps its offset, an unshadowed one loses 1. So **below the new
bracket a down band can only shrink, at and above it a down band can only grow**; graceful means every offset 0.

## 2. The rules (step 1)

| item | statement (line on n dots before the insert) | check |
|---|---|---|
| **B1** down repair | D < M. The new line is graceful iff the shadow of g is exactly {one of the two D-brackets} ∪ {every bracket of length D+1..M−1} ∪ {the k longest brackets, lengths n−k..n−1} for some k with n − k ≥ M + 1, and v is at distance n − k. The new bracket takes row n − k. | all one-band lines n ≤ 11, 0 disagreements |
| **B2** up repair | D > M. Graceful iff the shadow is {every bracket of length ≥ e} minus the band (lengths M+1..D−1 and one D), with e ≤ M, v at distance e. | same run |
| **B3** offset rule | as in §1, for any line; band-to-band moves in the down class: rows below r may only leave the band, rows at or above r may only join it. | same run; every insert, 0 disagreements |
| **B4** down creation | From a graceful line on n dots: the new line has a down band (D, M) iff the shadow is {every bracket of length ≥ e} minus {lengths D..M−1}, with e ≤ D < M ≤ n. The hole in the sorted shadow is the band. | every graceful line n ≤ 12, 0 disagreements |
| **B5** up creation | From a graceful line: an up band (D, M) iff the shadow contains every bracket of length ≥ e and, below e, exactly one block of lengths M..D−1 (M < D ≤ e). | same run |

*Arguments.* B1: old sorted lengths are ℓ_i = i except ℓ_i = i − 1 on the band ranks D+1..M; the target is t_i = i
(i < e), i + 1 (i ≥ e). On a band rank c_i = t_i − i + 1 ≤ 1 forces t_i = i, so every band rank is below e, i.e.
e ≥ M + 1, and c_i = 1 there; off the band c_i = [i ≥ e]. Translate ranks back to lengths: rank D+1 is one of the two
D's, ranks D+2..M are lengths D+1..M−1, ranks ≥ e are lengths ≥ e, and k = n − e. B2 is the same with ℓ_i = i + 1 on
ranks M..D−1 (they must sit at or above e, where c_i = 0). B4, B5: start from ℓ_i = i, target the band multiset with
e removed, and read c_i off. Each is a few lines; none is refereed.

Reading. T2 is B1 with an empty band. A one-band two-leaf move is therefore **"sorted gap with a hole, then sorted gap
plus the hole"**: the first leaf goes where the shadow is a top set missing rows D..M−1 (B4); the second goes where the
shadow is exactly those missing rows (one D-bracket and the rows D+1..M−1) plus a top set (B1). Up bands are the dual:
the first shadow has an extra block below a top set, the second shadow is a top set with the band removed.

Two consequences that cost nothing:

* **A band at the top can never be repaired in one step.** If M = n − 1 (missing the longest length; this is what an
  end insert on a graceful line makes), B1 needs e ≥ n, so e = n and the leaf goes at an end gap, whose shadow is
  empty; but the band is not empty. The same holds after any number of top-band steps, so a walk whose band always
  touches the top builds exactly what single graceful inserts build (547 of 551 trees at 12 in §3; this matches
  FINDINGS row 33).
* Counts (n = 11): from the 12,751,404 one-band lines, 3,149,498 inserts are graceful (1,686,902 from down bands,
  1,462,596 from up bands); down-to-down inserts split as grow above the new row 84,382,686, shrink below it
  42,240,958, straddle 77,382,786, jump (old band repaired, fresh band above) 1,652,196. The shrink case is always a
  sub-band of the old band, as B3 says.

## 3. Walks in C1 and a normal form (step 2)

Walk: start from the 2-dot line, add one leaf at a time, every line graceful or one band, last line graceful. With no
further restriction this builds every tree checked (persisting down bands: all trees on n ≤ 12; repaired at once: all
trees on n ≤ 13, as `src/dmine` found to 14), so the question is which narrow form still builds everything. Moves
with the second leaf hung on the first make no difference: forbidding them leaves the reached graceful lines unchanged
(940,821 up to mirror at 13 either way, mode `io` against `i`). Tournament, one sentence each; trees counted against
all trees on n dots; "up to mirror" line counts.

| candidate normal form (mode letters of `walk.cpp`) | result |
|---|---|
| The band always touches the top (missing length = longest), may persist (`t`), or repaired at once (`ti`) | **Fails** n = 12: 547 of 551, identical to graceful inserts alone (proof in §2); smallest misses are the four FINDINGS row 33 trees, e.g. edges 0-6 0-1 1-2 2-3 3-4 3-5 6-7 7-8 7-10 8-9 10-11 |
| The repair puts its bracket in the top row (`r`, `ri`) | **Fails** n = 12 (547 of 551; the same argument: e = n forces an empty shadow) |
| A band is only made by an insert at an end gap, then may persist (`e`) | holds n ≤ 12 (551 of 551) |
| A band is only made by a leaf on an end dot, repaired at once (`si`) | **Fails** n = 12: 548 of 551; e.g. edges 0-7 0-1 1-2 2-3 2-5 3-4 5-6 7-8 7-10 8-9 10-11 |
| The band touches the bottom (length 1 doubled), repaired at once (`bi`); also width 1 (`bwi`), persisting (`bw`), up band at the bottom (`Ubi`), down or up width 1 at the bottom (`ubwi`) | **Fails** n = 15: 7,740 of 7,741 in every variant, always the same tree X15 (two degree-3 vertices at distance 6, each with two legs of length 2; edges 0-8 0-1 1-2 2-3 3-4 3-6 4-5 6-7 8-9 9-10 10-11 10-13 11-12 13-14). They all hold at 14, and `bwi`, `ubwi` hold again at 16 (19,320 of 19,320). |
| Up band only, width 1, bottom (`Ubwi`) | **Fails** n = 14: 3,157 of 3,159; e.g. edges 0-6 0-1 1-2 2-3 3-4 4-5 6-7 7-8 7-11 8-9 8-10 11-12 11-13 |
| Up bands only, repaired at once (`Ui`) | holds n ≤ 13 |
| Width 1 (`w`, may persist) | holds n ≤ 13 |
| **Width 1, repaired at once (`wi`)** | **holds n ≤ 15** (7,741 of 7,741) |
| Up band, width 1, repaired at once (`Uwi`) | holds n ≤ 14 |
| The band starts at the new bracket (new bracket = doubled length), repaired at once (`ni`) | holds n ≤ 13 |
| **Width 1 and the new bracket is the doubled one (`wni`): a T2 insert one dot short** | **holds n ≤ 15** |
| **…and the repair uses the smallest new bracket e = M + 1 (`wnim`)** | **holds n ≤ 16** (19,320 of 19,320) |
| Mirror: a T2 insert one dot too far, repaired at once (`Uwni`) | holds n ≤ 15 |
| **…with the extreme repair e = M (`Uwnim`)** | **holds n ≤ 16** (19,320 of 19,320) |

**The near-miss move (`wnim`), fully explicit.** Graceful line on m dots, a sorted gap g1 whose shadow is the k longest
brackets (lengths D+1..m−1, so T2 would hang a leaf at distance D+1).

1. Hang leaf ℓ1 at g1 on a dot at distance **D** (one short). Its bracket lands in row D, which is taken: D is
   doubled and row D+1 is empty, a band of width 1 (B4 with e = D, hole = {D}).
2. Hang leaf ℓ2 at a gap g2 whose shadow is **the same k brackets plus exactly one of the two row-D brackets** (the old
   one or ℓ1's), on a dot at distance **D + 2**. The shadowed D-bracket rises into the empty row D+1, the k brackets
   rise to D+3..m+1, and ℓ2's bracket takes D+2 (B1 with M = D+1 and k maximal).

So the move is fixed by one sorted gap and one row-D bracket; the second shadow is the first one plus one bracket.
Smallest essential instance (`example.py`): line 1-0-2 on slots 0, 1, 2 (edges 0-1, 0-2); g1 = 2 with shadow {2},
leaf on slot 1 at distance 1 (lengths 1, 1, 3); g2 = 1 with shadow {1, 3}, leaf on slot 3 at distance 3; result
edges 0-4 0-2 2-3 1-4, lengths 1..4. The mirror move (`Uwnim`): at a sorted gap whose shadow is the k longest
brackets (lengths M..m−1), hang ℓ1 one dot **too far**, at distance M+1 (M+1 doubled, M missing: an up band of width
1, B5); then hang ℓ2 at a gap whose shadow is the k shadow brackets and ℓ1's bracket minus one of the two (M+1)'s, on
a dot at distance M (B2 with e = M).

**Observation (all trees on n ≤ 16).** Every tree on at most 16 dots is built from one edge by graceful single inserts
(T2) and near-miss moves. T2 alone fails at 12; the near-miss band sits right under the shadow wherever that is, and
pinning the band to the bottom instead loses X15.

## 4. Potentials and greedy walks (step 3)

`greedy.cpp` builds one tree in one pass, no backtracking: at each step it takes the best legal insert by a
lexicographic score. Scores tried (one letter each): G graceful result first; S no stranded waiting vertex; C most
legal inserts left; V most waiting vertices with a graceful insert left; N narrowest band; L / H lowest / highest band;
P / p largest / smallest remaining subtree first (the degree-type data of `src/rankdeg` enter only through this);
"2" a two-step lookahead (best strandedness and insert count after any next move). Classes: g graceful only, i band
repaired at once, d down bands may persist, u down and up bands may persist, and the near-miss classes of §3.

Expected before running: at 30 dots random trees at most 25%, caterpillars 80% or more, spiders and T(a,b,L) 30–60%;
50 dots about half; 100 dots near 0 except caterpillars.

| run | random | caterpillar | spider | T(a,b,L) | lobster |
|---|---|---|---|---|---|
| 30 dots, 20 trees, "S2C", class u / i / g | 4 / 1 / 1 | 13 / 13 / 20 | 1 / 0 / 0 | 9 / 4 / 6 | 5 / 0 / 1 |
| 50 dots, "S2C", class u / i / g (20 trees; T(a,b,L) and lobsters 10 trees) | 1 / 0 / 0 | 13 / 14 / 20 | 0 / 0 / 0 | 5 / 1 / 1 | 1 / 0 / 0 |
| 100 dots, 10 trees, one-step "SC", class u / i / g | 0 / 0 / 0 | 8 / 8 / 10 | 0 / 0 / 0 | 2 / 0 / 0 | 0 / 0 / 0 |
| 30 dots, 40 trees, 2 starts, every one-step score above, class u and d | 0 to 1 of 40 for every score | | | | |
| 30 dots, 20 trees, "S2C", near-miss classes wnim / uwnim | 0 / 1 | | 0 / 0 | 9 / 9 | |

Where the runs stop (`mean_short`, dots missing at failure, random trees, "S2C"): class g 9.2, i 5.9, d and u 1.1 at
30 dots. With persisting bands the walk almost never strands; it fails at the very end because the last band cannot be
repaired. Allowing the last line to keep its band (`FINALBAND=1`, i.e. asking only for a one-band line of the whole
tree) gives 17 / 18 of 20 at 30 dots (classes d / u), 8 / 9 of 20 at 50, and 0 of 10 at 100 with one-step scores,
which stop about 50 dots short. At 100 dots the one-step runs stop 40 to 80 dots short on random trees, spiders and
lobsters in every class (persisting bands get furthest: 50.6, 44.5, 38.4 short against 79.9, 64.5, 52.0 for graceful
only). So the band buys slack in the middle and gives it back at the end.

Compared with what the notebook had: the line-aware two-step greedy of `src/chainline` (FINDINGS row 42) built 32 of
100 random trees at 30 to 50 dots from a fixed start. Nothing here beats it. **Fails**: no score tried is search-free
at 30 dots; the failures are spread over every family except caterpillars, where single inserts alone are best (bands
distract: 13 of 20 with bands against 20 of 20 without). The one family where persisting bands clearly help is
T(a,b,L): 9 against 6 of 20 at 30 dots, 5 against 1 of 10 at 50, 2 against 0 of 10 at 100.

## 5. What survives, and what a proof needs

1. (B1–B5, argument written, not refereed; checked exhaustively to n = 11 / 12.) The repair and creation rules for one
   band, and the offset rule. In particular a one-band two-leaf move is "sorted gap with a hole, then the hole plus a
   top set".
2. (Observation, all trees on n ≤ 16.) **Every tree is built by T2 inserts and near-miss moves**: a T2 insert placed
   one dot short, then a leaf whose shadow is the first shadow plus one row-D bracket, at distance D+2. The same holds
   with the mirror move (one dot too far) in place of it.
3. (**Fails**.) No greedy or potential found; candidates and their numbers in §4. The universal form (every line in the
   class admits a continuation) was already dead at 4 to 7 dots (`src/dmine` §4).

What a proof of 2 would need: for every tree T and every T2-stuck position, a vertex v with a sorted gap at distance
D+1 (so the near-miss is available on v at distance D) and a second leaf whose parent sits at distance D+2 from a gap
under the same top set plus one row-D bracket. In tree terms the two leaves hang on dots at distances D and D+2 from
two gaps under the same top rows, so the move needs **two waiting vertices**, or one waiting vertex with two children,
in a fixed geometric relation. An induction would have to say why some build order always offers such a pair; none of
the tested orderings (§4) does, so this is where the next search should look: mine, along the n ≤ 16 chains, which
vertex pairs the near-miss moves use (same parent, parent and grandchild, two leaves of one spider leg, …) and look
for a pairing rule read off the tree.

## 6. Commands

```sh
g++ -O2 -o bandrule bandrule.cpp     && ./bandrule 11      # B1, B2, B3 on all one-band lines; about 11 min at 11
g++ -O2 -o createrule createrule.cpp && ./createrule 12    # B4, B5 on all graceful lines; seconds
g++ -O2 -o walk walk.cpp
./walk wnim 16        # near-miss normal form; minutes and several GB at 16 (16 dots is the packing limit)
./walk Uwnim 16; ./walk wni 15; ./walk wi 15; ./walk ti 13; ./walk si 13; ./walk bwi 16; ./walk Ubwi 16; ./walk - 12; ./walk e 12
DUMP=15 DUMPF=trees15.txt ./walk bwi 15 && python3 missing.py 15 trees15.txt   # list the missed trees (needs networkx)
python3 example.py; python3 example.py up                 # smallest essential near-miss moves
g++ -O2 -o greedy greedy.cpp && ./runbig.sh               # §4 table (about 1 h); single runs: ./greedy S2C u rand 30 20 1
FINALBAND=1 ./greedy S2C u rand 50 20 1                  # one-band end line allowed
```
