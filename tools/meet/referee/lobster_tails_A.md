# Referee lobster_tails_A: long tails with a leg on every second spine node

**Verdict: stands with repairs.** The tail statement holds for every n ≥ 19, as far as I can attack it. I found no counterexample and no pair the statement promises that search calls impossible. All three parts were rebuilt with programs written before I opened the writer's. The repairs are to wording: the *state* in (b) is described too briefly, two reasons in (a) are missing, and one count is doubled. By the house rule the statement is not **Proved** yet: reader B still has to write the clean proof.

Under review: [`TAILS.md`](../../../src/lobster/TAILS.md) §1–2 and the lines of [`SCAN.md`](../../../src/lobster/SCAN.md) it uses (§2 forcing, §4 cut). Programs: [`work_lobster_tails_A/`](work_lobster_tails_A/). I read one program of the writer, `tailall.cpp`, after mine had run.

| Part | Verdict |
|---|---|
| Reduction to p ≤ 2, q ≥ 4 | **NO GAP FOUND** |
| Parity with forcing | **NO GAP FOUND** |
| (a) cut at 47 to 54 nodes | reproduced |
| (a) step n to n + 8 | **NO GAP FOUND**; two reasons to add (§2) |
| (b) same state, so the block repeats | right; the state as worded is **incomplete** (§1). The writer's program uses a complete one |
| (b) the labellings | reproduced; the three exceptions are not exceptions |
| (c) search at 19 to 72 nodes | reproduced in full: see §3 |

## 1. The state in (b), written out

Let f be an α-labelling, built by increasing sum. At time t the edges with sum < t are *used*. A node is *placed* if one of its edges is used, or if it is a spine end (its place is asked for). A step is *finished* if all its edges are used. The state at t is:

1. a, b = lowest empty place on each side; the occupied places above them, relative to a and b;
2. t − a − b;
3. the first unfinished step of each strand: **its letter and its side**;
4. in the unfinished steps, which nodes are placed, by distance from the strand's first unfinished step, and their places relative to a, b;
5. condition: **all unfinished steps lie in the body, and the placed ones of the two strands do not overlap.**

TAILS.md omits 3 and 5. Without 3, a stretch in which the strands use 1 and 3 body steps could look like a repeat although both letters have changed; the next copy would then need a 0 where the word has a 2. Without 5, the ends of the word could be part of the block. The **number of unfinished steps** is not part of the state, but it matters: a top found elsewhere fits only if it needs a number of steps with the same remainder mod 4, and not more than there are. Otherwise "hence all n ≥ 73" would start later than 73. `tailall.cpp` has all of this (`w[f]`, `t.side`, `(da&1)||(db&1)`, `gap&3`, `gap <= fr-fl+1`), so only the text needs the repair.

**Why it then repeats.** Let the states at t and t′ be equal, with 4 body steps finished in between. By 3 each strand used an even number of steps, so 4 nodes were placed on each side. By 1 the occupied places at t′ are those at t moved up by 4, with 0, 1, 2, 3 filled in below; so t′ = t + 8 by 2. For r uses of the block: nodes placed before t stay; a node placed between t and t′ gets one copy for each k = 0, …, r − 1, moved up by 4k, and further along its strand by k times the steps that strand used; all others move up by 4(r − 1). By 4, an open node of copy k − 1 stands exactly where the next copy needs one. The copies fill places in blocks of 4 on each side and use the sums t + 8k, …, t + 8k + 7. The rest finds what it found at t′, moved by (4, 4) per copy. This is an α-labelling for every r ≥ 0, with p and q unchanged. ∎

## 2. Part (a), line by line

* **Joining rule:** right. P − 1 − d and d give the new edge the sum |x| − 1.
* **"Lengthen x" needs a reason.** The 4 new steps go into the body of x, and the result must be the longer w. True: x is itself a tail word and w starts with at most 3 steps before its body, so the body of x (4 steps or more, at most 3 before it) runs into the body of w. Inside one alternating stretch it does not matter where 4 steps are inserted. The same for y from the other end.
* **q ≥ 16:** p stays, the last place of x rises by 4 with the same depth, y is untouched. The pair of x stays in the statement because p ≤ 2.
* **12 ≤ q ≤ 15:** both places of y stay and all depths grow, so y stays in the statement only because one of its places is at most 2. This is asked for in the base and is inherited, so it is there at every later step.
* **Induction:** both pieces have at least 19 and fewer than n nodes. Closed.
* **"Stays allowed": right. The reason why weaker forcing cannot hurt was missing.** If a top extreme moves away, a forced node becomes unknown. On the side of the two-nodes: if all unknown nodes are two-nodes, their sum is still the total minus the known ones, the same mod 2; if not, the pair is free. On the other side: a two-node that becomes unknown among others makes the pair free. So allowed never turns into excluded.
* **"Conversely away from the extremes"** cannot be dropped: with a place at the top, excluded does turn into allowed (0 to 388 comparisons per size at 19 to 40 nodes). For p ≤ 2, q ≤ 15 fixed, or q ≥ 12 raised by 4, it never does.
* **8n + 20:** right.

**Forcing lemma.** Right. After the sums 0, …, k − 1 along the path, both sides are filled without holes and only the last node is open; two unused places have sum at least k + 1.

**A word used in two senses.** TAILS.md excludes by "the mod 2 rule with forcing"; SCAN.md and `solve.h` also exclude by a balance test. The n to n + 8 argument says nothing about balance. It does no harm: I asked every pair that parity alone allows, and all are met.

## 3. What I reproduced

My words are counted in both reading directions, with p ≤ 2, q ≥ 4.

| What | Program | Result |
|---|---|---|
| excluded is impossible, forced places are right | `forced` | every α-labelling of every word at 5 to 13 nodes, 000 included: 1,166 excluded pairs, none met; no forced place wrong |
| (b) all pairs, 73 to 80 nodes, q ≤ 11 | `loops` | 119,552 allowed pairs; a repeatable block for 119,549 |
| the other three | `cuts` | 1 0 0 (2 0)… 2 0 0 1, 79 nodes, (2, 9), (2, 10), (2, 11): a cut, and the step to n + 8 holds |
| insertion of the block | `insert` | all 119,549: states equal in full; block used 0 to 7 and 21 times, 1,075,941 labellings up to 248 nodes tested from the definition, none false; every size and pair at 73 to 80 is hit |
| (a) base 47 to 54 | `cuts` | 199,180 pairs with q ≥ 12, none without a cut; the written step done three times over, 776,868 tests, none false |
| allowed stays allowed | `cuts period` | 19 to 40 nodes: 11,923,470 comparisons, allowed to excluded never |
| joins really give labellings | `joins` | 195 joined labellings at 47 to 80 nodes, none false; 8 pieces not labelled in the time given |
| (c) small sizes | `small`, `rest`, `loops` | **all** allowed pairs, 19 to 72 nodes (q ≤ 11 from 47 on; more than the brief asked): 1,025,193 pairs, every one labelled and tested from the definition, none left open. At 59 to 72 nodes most come from repeatable blocks (`loops`, `insert`), the last 8,066 from `rest` |

**The writer's exceptions are not needed.** Repeatable blocks exist for all three pairs that `tailall` left to a cut. My program leaves three others, so *no* pair is known to need a cut in (b).

**The writer's labellings are not stored.** `lob_tails.tgz` holds logs only. I tested the one printed in the figure script and 6 that `tailall` prints with `SHOW=1`: all pass with my insertion. My 119,549 are in the scratch store (`lobster/lob_tails_refA_blocks.gz`; 191,544 more for 59 to 72 nodes in `lobster/lob_tails_refA_blocks59.gz`), so reader B can start from them.

**Count.** 121,856 pairs in TAILS.md counts words that read the same both ways twice. Different pairs: 119,552.

## 4. Own lead: the strands can read any letters

**Found: with blocks of at most 16 nodes, 38 states can be kept for ever, whatever letters come.** So the middle of *every* long lobster of class K, not only of a tail, can be built from sum 0 upwards without getting stuck. **Observation** (computer search, one program; tested on samples by separate code; no second reader). It is not a statement about whole lobsters yet: see "Missing".

A *clean state* has no holes: places 0 to a − 1 and 0 to b − 1 are used, the sums below a + b − 2 are used, and each strand has one open spine node. It is given by the depths (dL, dR) of the two open nodes below the lowest empty place of their side, and by whether they are on the same side. A block takes at least one letter from each strand and ends in a clean state. The next letters 0, 1, 2 may come in any order without 0 0 0. [`anyletters.cpp`](work_lobster_tails_A/anyletters.cpp) starts from all clean states and removes, round by round, those from which some letters give no block that stays in the set:

| nodes per block, at most | 10 | 11 | 12 | 13 | 14 | 15 | **16** |
|---|---|---|---|---|---|---|---|
| states left after each round | 0 | 2, 0 | 12, 0 | 9, 0 | 21, 0 | 38, 20, 3, 0 | 49, 42, 40, **40** |

The 40 are in [`anyletters_W16.lst`](work_lobster_tails_A/anyletters_W16.lst) (s0 = open nodes on the same side). Two of them, same side with equal depths (2, 2) and (3, 3), would put two nodes on one place; no block ends there, so 38 are real. (Depths at most 5 up to 12 nodes per block, at most 6 from 13 on.)

**Separate test** ([`playtest.py`](work_lobster_tails_A/playtest.py), shares no code): 152 games, four from each real state, against repeated patterns and random words, at least 80 nodes each. Every block was found and written out; all places and all sums of the whole middle were then checked. None failed.

**Missing for a statement about all of class K:**
1. *Bottom:* from the two ends on places p, q reach one of the 38 states. A finite check.
2. *Top:* from each state, close every remaining middle of some bounded size. Also finite, but **parity bites here**: if all that remains is 1 1 1 … or 2 0 2 0 …, some states cannot be closed. The set was found without looking at this. One has to choose the state with the parity that fits, or show that both kinds can be kept.
3. A second program for the set itself.

## 5. Not checked

* TAILS.md §3 (thresholds with `induct`, `far`) and §4 (Luiz's questions); SCAN.md §1, §3, §5 and its tables.
* The writer's own runs were not repeated, except `tailall` at 73 nodes for one minute. I read no other program of the writer.
* The cuts at 55 to 60 nodes that the writer also ran; the argument does not need them.
* "Allowed stays allowed" was compared to 40 nodes, not 60; beyond that it rests on the argument in §2.
* Both of my halves of (b), `loops` and `insert`, share the tree and test code in `common.h`.

## 6. Commands

```sh
cd tools/meet/referee/work_lobster_tails_A
for f in small rest loops insert cuts joins forced anyletters; do g++ -O2 -march=native -pthread -o $f $f.cpp; done
D=6 ./loops 73 80 11 4 cert.txt 57 72 2400      # 8 minutes on 4 cores
./insert cert.txt 73 80; ./cuts cut 47 54 12; ./cuts period 19 40; ./forced 5 13
ONLY=10020202020202020202020202020202020202001 ./cuts cut 79 79 9
for n in $(seq 19 46); do ./small $n $n 0 0 4 > s$n.txt; done; for n in $(seq 47 58); do ./small $n $n 11 0 4 > s$n.txt; done
./runrest.sh . 19 58 3                          # one pair stays open at 53 and one at 58: again with SEED=21 ./rest, and with ONLY=<word> PQ=p,q ./loops
D=6 ./loops 59 72 11 4 certm.txt 53 72 1500; cat cert.txt certm.txt > all.txt; LIST=1 ./insert all.txt 59 72 | grep OPEN | ./rest
./joins 47 62 60 1; ./joins 55 72 40 2; ./anyletters 16 7 4      # the last one: about 25 minutes
for i in 1 2 3 4; do python3 playtest.py $i 40 80; done
```
