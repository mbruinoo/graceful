# Referee A on the letter set `0123abcde` (`ALPHA4_2.md`, `ALPHA4_3.md`), 29 Dec 2026

## Verdict: stands (no gap, no counterexample); the list of exceptions must be cut from 201 to 30

**Theorem as it should be stated** (status **Observation** until reader B). Take a tree with at most 4 edges per node that has a path such that every
node is within 2 steps of it, and at every node of the path at most two branches hang off it, one of them a single leaf if there are two. **It has an
α-labelling exactly when it does not have the parity property and is not one of 30 trees of 8 to 15 nodes**
([`exceptions30.txt`](work_alpha4_2_A/exceptions30.txt)). By size 8 to 15: 2, 2, 5, 5, 6, 4, 4, 2.

24 of the 30 are the exceptions of [README §43.6](../../../README.md). The six new ones need the letter `3`; their words are `03eee` (13 nodes),
`03ede`, `03ae`, `030e` (14), `03be`, `03deee` (15).

**Corollary.** For these trees Question 6.2, part 1 (the brief's 6.2.1), of Brinkmann, Crevals, Mélot, Rylands and Steffen 2012, maximum degree 4, has
the answer yes: from 16 nodes on the parity property is the only obstacle (the question asks from 26).

My programs are in [`work_alpha4_2_A/`](work_alpha4_2_A) (`run.sh`; its steps were run one by one, the script itself not from start to end).
**How independent:** `indep_b.cpp`, `grow.cpp`, `trees.py` and `check_rows.py` were not opened. The row check and the class count were written before
I opened any program of the unit. My walk was written **after** I had read `collect.cpp` (for the state counts) and the previous referee A's
`walk.cpp`, whose design it follows; the reader, joins and code are my own. Expected weak places, written first:
[`expected.md`](work_alpha4_2_A/expected.md).

## The points

**0. Rows.** All 31,166 rows from the definition, as sum labellings and as α-labellings: 0 wrong (unpacked SHA-256 `0cf9224775d274e1…`).

**1. Words: complete.** By hand, referee A's argument on `012abcde` carries over: run the spine on to a leaf; the new spine node keeps at most single
leaves. By program ([`words.py`](work_alpha4_2_A/words.py)): lobsters grown leaf by leaf, class decided on every path of the tree, against the words up
to isomorphism: equal at every size 5 to 20 (154,366 trees of the class at 20).

**2. Joins: right.** The hand proofs of [the 43.6 proof file](../../../notes/proofs/lobster_deg4_one_file_B.md) §4 (turning, ring, shared node) use
nothing about the letters except that the two branch lists add up to a letter; the new addition is `d` + `c` = `3`. By program
([`build.py`](work_alpha4_2_A/build.py)): 1,000 random instances each of ring, shared node (24 pairs of letters, `dc` and `cd` among them), turning,
block after the cap, far end leaf; whole labelling tested from the definition: 0 wrong.

**3. Dropping larger sets: safe.** A state is (set, parity kind, node count up to 28). A state is dropped only for a kept subset with node count at
least as large and the same kind or "never parity". That is the rule in `collect.cpp` and in my walk; it is Lemma 6 of the proof file, which does not
depend on the letter set.

**4. My own walk: closes** ([`walk.cpp`](work_alpha4_2_A/walk.cpp)): 482,926 states, **0 refused**, 13 s. It uses fewer shared joins than the pages
allow, which can only refuse more. Controls: with the rows containing `3` removed, and with every 20th row removed, it refuses words at 29 nodes.

**367,559 against 367,608: threads only.** `collect.cpp` works in batches whose size is 128 times the number of cores and merges the threads' results
in thread order. I got 366,308 states on 1 core, 366,385 on 2, 367,694 and 367,566 in two runs on 4; 0 refused each time. A state count from this
program should not be quoted as a fixed number.

**5. Parity family: `3` adds none.** A `3` node has 4 edges, and so has its branch node with 3 leaves; they are neighbours, so one colour would have
both parities otherwise, which the property forbids. By program ([`extra.py`](work_alpha4_2_A/extra.py)): all 5,277,491 words of at most 22 nodes:
"has the property" (from degrees) = "in the family over `e 0` and `a c`, t odd", no mismatch. My walk excuses as parity exactly that family.

**6. At most 27 nodes: checked for this class**, without `DEG4.md`'s Observation. All 260,264,291 words read
([`walk.cpp`](work_alpha4_2_A/walk.cpp), `words`): 389 have no chain, 196 distinct trees. 72 have the parity property. The other 124 were put to a SAT
solver ([`decide.py`](work_alpha4_2_A/decide.py), own encoding): 94 (14 to 27 nodes) have an α-labelling, tested from the definition; **30 have none**.
These 30 are exactly the trees of [`exceptions.txt`](../../../src/lobster/deg4/exceptions.txt) that lie in the class (class decided by my own test).
On 3,389 words to 27 nodes, the 389 among them, my builder spells a word exactly when the walk program did not list it.

**7. Whole trees:** 1,000 random, periodic, few-letter and long-bare words of 28 to 1,000 nodes, built by my builder: 1,000 built, 0 wrong.

## Machine-only
The rows; the walk (two programs of the authors, one of mine); the 389 words of at most 27 nodes without a chain (authors' complete searches and my
SAT run agree on the 30). By hand: words, joins, dropping rule, parity.

## Not checked
`indep_b.cpp`, `grow.cpp`, `trees.py` (not run; the deputy ran `check.sh`). No new literature search: that of [`alpha4_onA.md`](alpha4_onA.md) §8 stands.
Letters `4` to `9`: not looked at.
