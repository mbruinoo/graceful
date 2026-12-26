# Referee on reader B: α-labellings of lobsters with at most 3 edges per node

26 December 2026. One reader, one session. Read: [B's proof](../../../notes/proofs/subcubic_lobster_alpha_26dec.md). Brief: [here](../../../notes/briefs/2026-12-26_subcubic_lobster_alpha_referee_on_B.md).

## Verdict: stands, with two small repairs to the wording

No gap in the three parts I was asked to attack. The repairs touch credit and a quotation, not the argument.

1. **Line 13 (Credit) and §2.** The spelling of these lobsters as words is also Younso's: a longest path as spine, the four letters `0`, `L`, `P`, `C`, a cap at each end ([younso_read.md](younso_read.md), "The word"). B lists the ring lemma, the numbered exits and the finite table, but not this. Add "the four-letter words".
2. **Line 154 (Question 6.2.1).** Say that the question is given in our words. Nobody in this chain has its exact text on file (see part 4).

Optional: §4 could say in which order a row lists its places (all spine nodes, then what hangs on them, then the caps). It is only in the head of `check.py`, and I first read the table wrongly without it.

| Part | What I did | Result |
|---|---|---|
| 1. §7, five trees | every case by hand; my own complete search | right |
| 2. finite graph | my own program, from the text | same 30 words, same single loop |
| 2. all lobsters covered | grown leaf by leaf, 3 to 16 nodes, against the words | equal at every size |
| 3. whole trees | my own builder, tested from the definition | 87,367 + 1,944 built, none wrong |
| 4. Question 6.2.1 | §8 by hand; our notes; the paper could not be opened | Corollary worded correctly against our notes |
| 5. Younso | our two reports on his paper; his page | right, but for repair 1 |

`check.py` ran once: all checks passed, 1.8 s. `five.py`: no labelling for any of the five.

## 1. The five trees

**By hand.** I redid each count from (p − 1)(q − 1) and each list of cases. The splits are complete, and the uses of turning and of swapping the two legs of `0PCL` are allowed ({2, 3} is {1, 2} turned; for {1, 3}, u = 4 is u = 0 turned and swapped). No missing case.

**Search with another plan** ([`alpha_census.cpp`](work_subcubic_alpha_onB/alpha_census.cpp)). It does not start from a tree. For each place of the gap it chooses, for each length, one edge above the gap, keeps to at most 3 edges per node and no cycle, and notes which trees appear. Lobsters that never appear:

| nodes | 7 | 8 | 9 | 10 | 12 | 15 | 3–6, 11, 13, 14, 16 |
|---|---|---|---|---|---|---|---|
| without α | `0P0` | `0PL` = `0C0` | `0CL` | `LCL`, `00CL` | `0PCL` | `0P0P0P0` | none |

So the whole Theorem is confirmed for 3 to 16 nodes without its table, words or ring step. The counts 1, 1, 1, 2, 1, 1 are also those our README §41 gives from Brinkmann et al. for *all* trees with at most 3 edges per node up to 15 nodes.

## 2. The finite graph

[`closureB.cpp`](work_subcubic_alpha_onB/closureB.cpp) was written before I looked into `check.py`. Its state is the last 6 letters with the exits reached at the last 7 cuts; nothing is dropped, so it has many more states.

* All 1,031 + 13 stored labellings are right.
* 1,203,425 states, 147 of them live. B's 19,619 and 115 are for states with the useless pairs dropped, so the numbers need not agree.
* Exactly one loop, 4 states, reading `0P0P`; from each of them the only live next state is the next one on the loop. One of the four is unserved.
* Unserved: `(0P)^k 0` with k odd, and 30 other words, the longest with 17 letters. 19 of these have a stored labelling, for the word or its reverse; the other 11 are the readings of the five trees.
* Merging states that cannot be told apart leaves an automaton of **63 states** for "served or not".
* All 1,398,100 words of 1 to 10 letters, in both reading directions, were also tested cut by cut without the graph: 19 unserved, all on the list.

**Coverage.** [`census.py`](work_subcubic_alpha_onB/census.py) grows all trees with at most 3 edges per node and picks lobsters by the definition (delete all leaves twice). From 3 to 16 nodes they are exactly the trees spelled by words (1, 2, 2, 4, 6, 11, 18, 36, 63, 123, 226, 439, 825, 1,596).

## 3. Whole trees

Built by Lemmas 1 and 2 with my own code; the tree is made from the word separately. Tested: labels 0 to n − 1 once each, lengths 1 to n − 1 once each, one gap below every edge.

* All 87,380 words of 1 to 8 letters: 87,367 built, none wrong. The 13 not built are the 11 readings, `0P0` and `0P0P0P0`.
* 2,000 long words, to 1,999 nodes, a third of them random or periodic, the rest aimed at the weak spots (the family with one letter changed, left-over words at both ends or in a row, long `0P` runs that are then broken): 1,944 built, none wrong. Not built: 55 family words and `00CL`, which my generator produced as it stands.

## 4. Question 6.2.1

* **§8 by hand.** Lemma 3 is right, including both parities. The Corollary follows: the five trees have at most 12 nodes.
* **Exact text: not seen.** The journal and both archive hosts are blocked here. Our notes hold it only in our own words (README §41): "for maximum degree 3 and at least 15 nodes, is the parity property the same as having no such labelling?" The nearest quotation is second hand, from Luiz's thesis p. 92, as [TAILS.md](../../../src/lobster/TAILS.md) §4 records it: "Do all trees with at least 15 vertices, maximum degree three, and without alpha-labellings belong to family F?" That F is the parity property is our reading there, not checked.
* Against both wordings, "a yes, for lobsters; open for all trees with at most 3 edges per node" is correct and claims no more than the Corollary gives. The definition of the parity property agrees with [our note](../../../notes/note_root_positions/note.md).

## 5. Credit to Younso

The method is credited to him, and his claim (graceful, all sizes) is stated as his and as not peer reviewed. His page, as extracted, does not mention α-labellings, a gap or exceptions, so what B lists as added is not his by that reading. The one omission is repair 1.

## Not checked

* §§2, 3 and 6 were read, and I saw nothing wrong; they are referee A's part and I did not attack them again beyond the tests above.
* `shrink.cpp`, `mutate.py`, §10 (how small the table can be), the pictures.
* Whether the statement is new. Younso's own table.
* My programs were compared with B's results, not with B's code.

## Run it

```sh
cd tools/meet/referee/work_subcubic_alpha_onB
g++ -O2 -o closureB closureB.cpp && ./closureB ../../../../notes/proofs/check_subcubic_lobster_alpha 10 8   # 15 s
g++ -O2 -o alpha_census alpha_census.cpp && python3 census.py 16 > lob.txt && ./alpha_census 16 < lob.txt   # 6 s
```
