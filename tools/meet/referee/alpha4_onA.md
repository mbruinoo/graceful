# Referee A on ALPHA4 (degree-4 lobsters, letters 012abcde), 28 Dec 2026

## Verdict: stands (no gap, no counterexample), with repairs of wording

The result of [`ALPHA4.md`](../../../src/lobster/ALPHA4.md) holds under my own programs. Status stays **Observation** until reader B. Two of its sentences were
incomplete or weaker than the facts (repaired on the page, §Repairs). One thing in the author's code is unsafe in principle and harmless here (point 3).
My programs were written from the page, `DEG4.md` and the rows before I opened `auto.cpp`, `indep.cpp` or `table.h`; `check_rows.py` was not opened. They are in
[`work_alpha4_A/`](work_alpha4_A) (`run.sh`). Expected weak places, written first: [`expected.md`](work_alpha4_A/expected.md).

Every row of the frozen file was tested from the definition first: **5,418,680 rows, 0 wrong** (SHA-256 as on the page).

## The points of the brief

**1. The words: complete.** *By hand:* a spine can be run on to a leaf at both ends. If the end node u has a neighbour v that was a branch of u, v joins the spine; v's
other neighbours are leaves, at most 3; going on to one of them leaves v with at most two single leaves (`d`, `0`, or bare), and u has one branch fewer. So the condition
survives. *By program* ([`words.py`](work_alpha4_A/words.py)): lobsters grown leaf by leaf, class decided by "some leaf-to-leaf spine meets the condition", against all words,
up to isomorphism: equal at every size 5 to 20 (148,503 trees at 20; 189,009 lobsters).

**2. The joins: right.** Write a labelling as numbers counted from 0 inside each colour; it is an α-labelling with the gap between the colours exactly when the edge sums are 0, …, m−1 once each.
Row `B p w q`: first spine node on p counted from 0, last on q counted from the top of its colour.
* *Ring.* Old tree on I nodes, sums 0 … I−2, its last spine node x in colour E at e = |E|−1−q; F the other colour. Block with first node f on p. Put the block's colour of f above F, its
  other colour above E. Block sums rise by |E|+|F| = I, to I … I+m−2. The new edge x f has e + |F| + p = I−1 + p − q, which is I−1 when p = q. The block's last node stays at the same distance from the top. ∎
* *Shared node.* x on q = 0, so e = |E|−1; block entered on p = 0 at the same node. Block colour of x goes up by |E|−1, the other by |F|: x agrees, the other block nodes are new numbers, block sums
  rise by I−1 to I−1 … I+m−3. ∎ (It joins the branch of the old last letter and the branch of the block's first letter into one two-branch letter.)
* *Reversal.* Replace every number by (size of its colour) − 1 − number: a sum s becomes m−1−s (m edges), and p, q change places. A `T` row turned over is a block ending in the far leaf `e`. ∎
* *Cap; far end leaf.* The cap alone is a single node on q = 0, so a block with p = 0 may follow it; the far leaf is the one-node block `e`, p = 0, after q = 0.

*By program* ([`joins.py`](work_alpha4_A/joins.py)): 1,000 random instances of each of ring, reversal, shared node, cap, far leaf, whole labelling tested from the definition: 0 wrong.

**3. Dropping larger sets: safe as coded; the page said too little.** After a word u, what can follow depends only on the set of rows part-way (the finished places are read off it; the shared join asks about
the same set). Acceptance depends also on the parity kind of u and its node count. So (set, parity kind, count up to 28) is a complete state. Dropping (S, k, n) for a followed (S', k', n') is safe when
S' ⊆ S, **n' ≥ n**, and k' = k or k' can never become a parity word: then every ending the followed state finishes, or excuses, the dropped one does too. With n' < n it would be **unsafe** (the followed
one may excuse an ending as small). `auto.cpp` and `indep.cpp` both apply the safe rule. No wrongly dropped word can be built from it.
*Remark on code:* `auto.cpp` does not follow a state whose set is **empty** unless `STRICT` is set; such a word has no continuation at all, so this would hide refusals. Harmless here: `indep.cpp` and my walk
follow them and refuse nothing.

**4. My own walk: closes, nothing refused** ([`walk.cpp`](work_alpha4_A/walk.cpp): own reader, joins written from the text, trie made minimal, smallest sets first).

| letters | rows | states followed | refused non-parity words of 28 nodes or more |
|---|---|---|---|
| `abcde` | those of at most 14 letters | 4,869,627 | 0 |
| `012abcde` | those of at most 14 letters | 6,455,757 | 0 |

*A certificate worth keeping:* the 1,943,698 rows over `012abcde` of at most 14 letters (11 MB packed; the frozen file is 5,418,680 rows) accept everything. It is in the scratch store,
`deg4/alpha4_refA_rows14_28dec.txt.xz` (SHA-256 unpacked `779e2a91da26738f5a7dceaaa5e29f4a9c53a89416a344cced3dce14ac1775e2`). Nearly all the saving is the letters: only about 200 rows over these letters are longer.
The saved file itself was walked again: same 6,455,757 states, 0 refused. I did not try to cut it further.

**5. The parity family: right, and exactly what is excused.** The count of `DEG4.md` §2 checks by hand: k = 2t+1, m = 2(e+a)+4(z+c), l = 2e+4z+2c, and m(m−1)/2 − l(l−1)/2 ≡ a+c = t.
My walk excuses as parity only words e|0 ((a|c)(e|0))^t with t odd. [`p5.py`](work_alpha4_A/p5.py): on all 58,781 trees of the class with 3 to 18 nodes, "has the property" (from degrees) = "some word of it is in the family"
(8 trees); 2,000 random family words of 28 to 40 nodes all have the property from the definition, also in Brinkmann's form of the criterion. A complete (SAT) search confirmed "no α" at 7, 13, 15 nodes;
**larger ones were not searched** (a counting obstruction is very slow for SAT). The hand proof covers every size.

**6. At most 27 nodes: now checked for this class without `DEG4.md`'s Observation.** The page rests on two programs (the word table with direct search, and `second.cpp`, which lists all trees to 27 nodes).
Mine ([`small.cpp`](work_alpha4_A/small.cpp)): every word of the class up to 27 nodes, **236,456,825 words**, asked for a chain of rows. 202 are parity words (none has a chain, as it must be); **67 others** have none
([`missed27.txt`](work_alpha4_A/missed27.txt)). A SAT solver (own encoding, [`sat.py`](work_alpha4_A/sat.py)) labels 8 of them (tested from the definition) and finds no α-labelling for the rest: **24 trees**.
These are exactly the trees of [`exceptions.txt`](../../../src/lobster/deg4/exceptions.txt) that lie in the class; each of the 24 listed ones was confirmed to have none. The largest has **14 nodes**.
So for this class the statement is: α unless parity property or one of **24** trees of 8 to 14 nodes. The 201 and "at most 25 nodes" are true and far weaker.

**7. Whole trees:** 1,000 words (random, periodic, few letters, long bare stretches), 28 to 1,000 nodes, built from the at-most-14-letter rows by my own [`build.py`](work_alpha4_A/build.py): 1,000 built, 0 wrong, 0 not built.

**8. Prior work** (LITERATURE.md, then a web search; snippets only unless said).
* [Brinkmann, Crevals, Mélot, Rylands, Steffen 2012](https://dmtcs.episciences.org/569), Question 6.2, part 1, quoted from the author's verified transcription (AI readers; the site was not reachable from here): "Let T be a tree of
  maximum degree 3 and at least 15 vertices, or maximum degree 4 and at least 26 vertices. Is the parity property for T equivalent to T having positive α-deficit? Note that by Lemma 1 from Rosa and Širáň (1995) this would imply that
  the α-deficit of trees with maximum degree 3, resp. 4 is at most 1." Their trees of maximum degree 4 were checked to 32 vertices (abstract). ALPHA4 answers part 1 with yes **for this class of lobsters** only.
* Lobsters with at most 3 edges per node: our [README §43.3](../../../README.md); partial earlier results by Luiz, Campos and Richter (LITERATURE.md). Their 2019 article is unread.
* [Ghosh, arXiv:1306.2932](https://arxiv.org/abs/1306.2932): classes of lobsters with α-labellings (read earlier). Panigrahi–Mishra 2009 (joins keeping α): not opened. [Zhu, uniform lobsters](https://zenodo.org/records/24082641): not this class.
* Antichain method: [De Wulf, Doyen, Henzinger, Raskin, CAV 2006, LNCS 4144, 17–30](https://doi.org/10.1007/11817963_5): reference confirmed.
* Searches for α-labellings of lobsters of maximum degree 4, of caterpillars with a path at each spine node, and for automaton proofs of labellings found **nothing stating this result**. This is not a full search.

## What remains machine-only
1. The rows: that these labellings exist (each one is tested from the definition).
2. The walk: that every word of every length is a chain of rows (two programs of the author, one of mine).
3. Trees of at most 27 nodes not covered by rows: 67 words, of which 24 distinct trees have no α-labelling (complete search; author's two programs and my SAT run).

By hand: the word description, the joins, safety of dropping, the parity obstruction.

## Repairs made to the page
Step 3 (the two extra conditions on dropping); the Question is 6.2, **part 1**; the exceptions inside the class are 24 trees of at most 14 nodes; the "prior work" line; the meaning of `p` and `q`.

## Not checked
`check_rows.py` and `trees.py` (not run or read); the author's state counts (I did not rerun `auto.cpp` or `indep.cpp`); the sets `0abcde`, `01abcde` separately (contained in `012abcde`); the full-letter-set table and "Forced starts" on the page.
