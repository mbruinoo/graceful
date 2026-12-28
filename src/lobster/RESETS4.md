# Degree-4 lobsters: cutting every word into stretches (28 Dec 2026). The middle is closed, the endings are not

**Result (Observation: one session's programs, not refereed; the check is finite and covers every length).** Take any lobster with at most
4 edges per node, read along its spine. It can be cut, from the first end leaf on, into stretches from a fixed finite table, each ending on
place 0, 1 or 2 (inside a long bare run, one stretch stops on place 5 and the next returns to 0, 1 or 2), until what is left is shorter than the next
stretch (§9). Each stretch has an α-labelling between its places. **What is missing:** finishing what is left at the far end (§10). The
brief's method for it, growing the unfinishable endings backwards from the far end, was run for one round and did not close. It left 32 million
failing words, too many to search here; a sample looks like gaps in the table, not like words that cannot be finished. So the
Conjecture of [`DEG4.md`](DEG4.md) is not yet shown, and no induction is written for whole trees.

![a start and 11 bare nodes, from place 0 to place 5](../../figures/lobster_deg4_bare.png)

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| word, letter, place, block | as in [`DEG4.md`](DEG4.md) | `00000`: five spine nodes with two leaves each |
| stretch | some letters in a row, labelled by one block or by blocks joined as in `DEG4.md` §1 | picture above |
| pair (p, q) | the stretch can be labelled from place p (first node) to place q (last node) | (0, 3), lower picture |
| reset, for a window W | a stretch with every pair (p, q), p and q in W | `00000` has every pair with q − p divisible by 3 and no other, so it is not a reset for 0 to 5 |
| rest | what is left at the far end: a word ending in the far end leaf with no first stretch ending on place 0, 1 or 2 | |
| bare stretch `e^k` | k spine nodes in a row with nothing hanging | `eeee` |

## 9. The middle: places 0, 1, 2, and bare stretches (brief `2026-12-28_degree4_bare.md`)

Check of the reading in the brief: eight starts were right for places 0 and 1; place 2 had not been finished. It adds one start.

**Into {0, 1, 2}.** From places 0, 1, 2 every word of 24 letters begins with a stretch ending on 0, 1 or 2, except nine **starts** followed by bare nodes only:

| From place | Starts | Words open at length 1, 2, 3, … |
|---|---|---|
| 0 | `4`, `7`, `9d` | 8, 69, 181, 163, 112, 50, 25, 6, 4, then 3 |
| 1 | `ee4`, `ee5`, `ee7`, `ee8d`, `ee9` | 9, 66, 278, 726, 1232, 891, 671, 197, 95, 26, 21, 8, 6, then 5 |
| 2 | `ee8` | 10, 95, 631, 2181, 5593, 4677, 4388, 1196, 502, 109, 26, 3, 2, then 1 |

(`4`: two arms with one leaf each; `7`, `8`, `9`: two arms with 2+2, 2+3, 3+3 leaves; `d`: a leaf; `e`: bare.)

* **(B1)** Each start s, from its place, followed by m bare nodes has a block ending on **place 5**, for every m from 11 to 22; and 12 bare nodes have a block from 5 to 5.
  Joined, this gives every m ≥ 11.
* **(B2)** From place 5, every word that begins with 4 bare nodes and then another letter begins with a stretch ending on 0, 1 or 2
  (open at length 5, 6, …: 12, 112, 242, 507, 309, 321, 83, 55, 2, 1, 1, 0 at length 16).
* **(B3)** A start with fewer than 15 bare nodes and then another letter is covered by the table above (only the pure bare words are open at length 24).

So: from 0, 1 or 2, either a word begins with a listed stretch into {0, 1, 2}, or it is s followed by m ≥ 15 bare nodes and then something else; cut after m − 4 of them
(place 5, B1), and go on from there (B2). The first end leaf is itself a stretch ending on place 0, so there is nothing more at the beginning.

## 10. The endings (open; brief `2026-12-28_degree4_endings.md`)

One session's programs ([`run.sh`](deg4/endings/run.sh) repeats every number here from the stored rows, about 20 minutes on 4 cores;
[expected counts](deg4/endings/expected.md) were written first). "No finish" means: no chain of listed stretches, and no single block found.

**Rests from the middle.** 8,542 rests (from place 0, 1, 2 and the bare-run state on place 5: 308, 1,467, 6,033, 734). The table's blocks finish
2,655. Of the other 5,887, a search with the far end's place left free finished 1,307, showed that 3,591 have no single block, and left 989
undecided. The 4,580 not finished are the starting set (195, 824, 3,328, 233).

**One round backwards.** A long rest that cannot be finished must be a listed stretch followed by a shorter such rest. Putting every listed stretch
in front of the 4,580 gives words that no stretch or chain yet finishes: 107.6 million. The listed stretches were recorded with the places they
had been searched for, not all the places they can arrive on; asking for the others (563,808 asks, 458,286 found) cuts this to **32.4 million**
(from place 0, 1, 2, 5: 0.16, 4.7, 24.5, 3.0 million).

**What the failures are.** A sample of 6,914 of them: 6,725 have a single block with the far end free (checked by
[`check_rows.py`](deg4/check_rows.py), 0 wrong), 189 undecided, none shown to have no block. So the sample looks like missing table rows.
**No word was found that cannot be labelled**, and none was proved to be impossible among the samples. It is not evidence about all 32 million.

**Why it stopped.** At about 370 searches a second, searching all of them takes about a day, and each round may add more. Adding all stretches of
up to 5 letters for places 0 to 6 barely changed the counts (10.60 against 10.65 million failing state and next-stretch pairs; a side run, not in
`run.sh`), so short gaps in the table are not the cause. Steps 3 to 5 of the brief (the forced kinds, the induction, built trees, the referee brief)
were not done.

**A cheaper route, not tried.** Ask only for the arrival places that the failing words need, most frequent stretch first, and re-count after each
batch; or let the rest be finished by one search on its last 10 to 15 letters, after a stretch chosen to end on a place that search can use.

---

# History (§1 to §8: how the cut was found)

## 1. Shares of resets (**Observation**, rows of the 27 Dec table only; lower bounds)

| Window | 3 letters | 4 letters | 5 letters |
|---|---|---|---|
| 0 to 5 | 0 | 1.1% | (table too thin) |
| {0,1,2} | 10.8% | 42.6% | 30.8% (thin) |
| {0,1} | 34.6% | 70.4% | 65.2% (thin) |
| {0} | 69.0% | 92.4% | 91.8% (thin) |

The table is nearly complete only to 4 letters (a direct search found 823 further pairs at 3 letters), so the 5-letter column says nothing about the truth.
The window 0 to 5, expected at 35% for 4 letters, is far rarer.

## 2. A weaker condition is enough

The induction needs no forgetting. If from every place of a set S every long word begins with a stretch that ends in S, then every word can be cut for ever.
* **Observation.** From place 0, all words of 8 letters begin with a stretch from 0 to some place in 0 to 5 (words are grown only where no such stretch exists:
  6, 51, 114, 84, 72, 22, 9 left at 1 to 7 letters, 0 at 8; the last step used 2 rows found by search). This is **not** closed: it says nothing from places 1 to 5.
* S = {0} does not look possible. `6`, `8b`, `a7`, `29a`, `be90ed` followed by 1 to 10 bare nodes have **no single block** from 0 to 0 (complete search),
  while other places q appear as the bare stretch grows.
* Forced words (`DEG4.md` §6) rule out most places for a set that does not look ahead: `000…` keeps q − p divisible by 3, `bbb…` keeps it even. So the set must depend on the next letters
  (a state = place + next few letters). That fixed point ([`safe.cpp`](deg4/resets/safe.cpp)) is written; it needs blocks from places 1 to 5 to about 8 letters, which the table does not have. At 5 letters it keeps nothing.

## 3. Each listed kind has its own stretches (**Observation**; complete search, one program; p, q in 0 to 5)

| Kind | Allowed pairs | Found | From length |
|---|---|---|---|
| `0^k` | q − p ≡ 0 mod 3 (12) | 12 | 6 letters |
| `(e4)^k` | the same (12) | 12 (24 requests undecided) | 8 letters |
| `(d7)^k` | the same (12) | **7**, 29 undecided at 6 letters | not reached |
| `b^k` | q − p even (18) | 18 | 6 letters |
| `(ea)^k` | q − p ≡ k mod 2 (18) | 18 | 8 letters (k = 4) |
| `e^k` | q = p only (6) | 6, at k = 12, 14, 15, 16, 18, 19, 20 | 12 letters |

Not done: mixtures inside a kind (only periodic words were tried), how a kind passes into another letter.

## 4. A bare stretch keeps the place (argued by hand, not refereed)

In a block, let a path of k spine nodes v1 … vk have an α-numbering from place p to place q: own numbers from 0 in each colour, edge sums 0 … k−2 once each. Then **q = p**.
*Why.* Add the edge sums: every node counts twice except the two ends. So (k−1)(k−2)/2 = a(a−1) + b(b−1) − p − x, where a, b are the sizes of the colours and x the number of vk.
* k even: a = b = k/2, x = a−1−q (vk is on the other colour). Both sides give 2a² − 3a + 1 = 2a² − 3a + 1 + q − p.
* k odd: a = b+1, x = a−1−q. Both sides give 2a² − 5a + 3 = 2a² − 5a + 3 + q − p. ∎

So a long bare stretch is never a reset, and it is never an obstacle either: at places 0 to 5 it can be passed over unchanged once k ≥ 12 (**Observation**, the k of §3).
An induction over states should treat `e^k`, k ≥ 12, as doing nothing to the place (the existence for all k ≥ 12 is not proved here).

## 5. What the search effort says

Most "undecided" answers are a weak search, not a wall: in a sample of 200 words with no stretch from 0 to 0 at 10 letters, one run at 200,000 steps found 0;
eight random restarts found 87, proved 92 impossible as single blocks, left 21 (one program; not in `run.sh`). Use restarts (`tries` of `blocks.cpp`).

## 6. To run it again

```sh
sh src/lobster/deg4/resets/run.sh DIR      # about 2 min on 4 cores with the table already in DIR/rows.txt; DIR empty otherwise
```

The numbers of sections 1 to 3 come out of this; the 488 rows it finds are tested from the definition (0 wrong) and are in the scratch store as `deg4/reset_rows_28dec.txt.xz`.

## 7. Next step, if wanted

Run the fixed point of §2 with data built on demand from places 1 to 5 (as [`loop.sh`](deg4/resets/loop.sh) does from place 0, with restarts),
states = (place, next one or two letters), bare stretches collapsed by §4. The 5-edge count (brief item 6) was not done.

## 8. Follow-up: moves between places 0 to 5 (brief `2026-12-28_degree4_moves.md`)

**Wanted (M).** From every place p in W = 0…5, every long word begins with a stretch from p to some place in W. Then any word can be cut into
such stretches, one after another; no reset and no memory is needed.

| From place | Result | Words still open by length 1, 2, 3, … |
|---|---|---|
| 0 | **closed at 8 letters** | 6, 51, 114, 84, 72, 22, 9, 0 |
| 1 | **closed at 14 letters** | 8, 58, 247, 610, 919, 374, 301, 67, 47, 7, 2, 2, 1, 0 |
| 2 | **closed at 12 letters** | 9, 81, 541, 1794, 4651, 2505, 3189, 319, 158, 12, 4, 0 |
| 3 | not decided | 13,671 open at 5 letters (6,193 of them proved to have no single block); a run with weaker search had 20,836 at 7 |
| 4, 5 | not run | |

**Observation** for 0, 1, 2: the counts come from the stored blocks alone ([`check.sh`](deg4/moves/check.sh): a second program reads them, and all
282,480 new ones pass the test from the definition; up to 85 nodes). Expected was that all five close.

![the block for 4d90909, places 2 and 1](../../figures/lobster_deg4_moves.png)

**The search was the wall, twice.**
* A block search run **backwards, with thousands of very short restarts**, found 100 of 100 sampled open words; forwards with two longer tries it
  found none of them ([`moves.cpp`](deg4/moves/moves.cpp); the sample run is not a committed command).
* 1,843 open words from place 2 all began with `4d90909`, which had never been searched hard. Its one block (picture) cleared them all. The program now
  searches the shared first letters of open words.
* So "undecided" counts, including those for place 3, say little. The 62-node limit of `blocks.cpp` is lifted to 126 ([`gen.py`](deg4/moves/gen.py)).

**Into 0, 1, 2 (superseded by §9).** From places 0 and 1 (place 2 was stopped at 8 letters and not closed there), eight words stay open to 20 letters, each a short start followed by bare nodes for ever:
`4`, `7`, `9d` from place 0 and `ee4`, `ee5`, `ee7`, `ee8d`, `ee9` from place 1. For example `4` and 15 bare nodes reaches places 3 to 8; place 0 is
impossible, places 1 and 2 were not found (also at 20, 30, 45 bare nodes). This is §4: the bare stretch keeps the place. Such a word needs a stretch that
takes in the letter after the bare nodes, or a place from 3 up. That (place, "inside a bare stretch") state is the next thing to try in place of places 3 to 5.

**Not done:** places 3 to 5; endings; beginnings (in the table's joins the first end leaf is a block ending on place 0, so (M) from place 0 should cover
them); the induction and the built trees.

```sh
sh src/lobster/deg4/moves/check.sh DIR                  # the table above for 0, 1, 2 from the stored rows
cd src/lobster/deg4/moves && python3 gen.py && g++ -O3 -march=native -pthread -o moves moves.cpp   # the search: ./moves P 012345 18 new.txt rows.txt
```
The new rows are in the scratch store, `deg4/moves_rows_28dec.txt.xz`. A fresh search need not find the same rows (threads).

