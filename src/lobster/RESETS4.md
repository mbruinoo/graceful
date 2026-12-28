# Degree-4 lobsters: forgetting stretches (28 Dec 2026). The theorem is not closed

**Later the same day (§8).** From places 0, 1 and 2, every long enough word begins with a stretch that ends on a place from 0 to 5 (**Observation**;
words of 8, 14 and 12 letters). Places 3, 4 and 5 are open, so the statement needed for an induction is checked by machine for half of the places.

**Result.** The kinds of spine words with forced places each have short stretches that connect every pair of places their
congruence allows (one kind, `d7`, not finished). Long bare stretches are the opposite: they forget nothing, a bare
stretch keeps the place exactly (argued by hand below, not refereed). From place 0, every word of 8 letters begins with
a stretch that ends on some place in 0 to 5 (**Observation**). The least length L at which every word outside the
kinds contains a reset was **not determined**, and no induction is written. The Conjecture of [`DEG4.md`](DEG4.md) stands as it was.

![one stretch, place 0 to place 0 and place 0 to place 3](../../figures/lobster_deg4_reset.png)

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| word, letter, place, block | as in [`DEG4.md`](DEG4.md) | `00000`: five spine nodes with two leaves each |
| stretch | some letters in a row, labelled by one block or by blocks joined as in `DEG4.md` §1 | picture above |
| pair (p, q) | the stretch can be labelled from place p (first node) to place q (last node) | (0, 3), lower picture |
| reset, for a window W | a stretch with every pair (p, q), p and q in W | `00000` has every pair with q − p divisible by 3 and no other, so it is not a reset for 0 to 5 |
| bare stretch `e^k` | k spine nodes in a row with nothing hanging | `eeee` |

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

**Smaller W does not work (from 0, 1, 2 into 0, 1, 2).** Eight words stay open to 20 letters, each a short start followed by bare nodes for ever:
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
