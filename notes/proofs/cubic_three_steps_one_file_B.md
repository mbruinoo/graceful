# α-labellings of trees with at most 3 edges per node, within 3 steps of a spine (reader B, 29 Dec 2026)

**Status: Proved** (computer-assisted; README §43.7; referee A stood, reader B passed, the helm read the hand part and reran the row check and the walk).
**Reader B's check: passed** (the commands are in §8). Computer-assisted: the proof uses a table of labelled stretches and two finite checks (§7). This page is meant to be read on its own.

**Theorem.** Let T be a tree with at most 3 edges per node that has a path P from a leaf to a leaf (the *spine*) such that every node is within 3 steps of P, and no node of P carries the **full two-level fork**
(a neighbour v off P with two further neighbours, each of which has two leaves). Then **T has an α-labelling exactly when it does not have the parity property (§3) and is not one of five trees**, with 8, 9, 10, 10 and 12 nodes (§6, picture).
The trees of the class with the parity property are those of §3, with 7, 15, 23, 31, … nodes.

Trees with the full fork on every possible spine are **not** covered here; they are in [`cubic_three_steps_eleven_B.md`](cubic_three_steps_eleven_B.md) (**Proved**).

In particular, for this class the maximum-degree-3 half of Question 6.2, part 1, of Brinkmann, Crevals, Mélot, Rylands and Steffen (2012: for large trees of maximum degree 3, is the parity property the only obstacle?) has the answer yes, from 13 nodes on.

![the five exceptions and the excluded fork](../../figures/cubic3_three_steps_B.png)

## 1. α-labellings as numbers inside each colour

A tree with m edges has m+1 nodes. A *graceful labelling* numbers the nodes 0…m, each once, so that the differences along the edges are 1…m, each once. It is an *α-labelling* if some k lies between the two
ends of every edge (one end ≤ k, the other > k).

Colour the nodes in two colours so that every edge joins two different colours. A **sum labelling** numbers each colour separately, 0, 1, …, size−1, so that the sums along the edges are 0, 1, …, m−1, each once.
A node's number in it is its *own number*.

**Lemma 1.** T has an α-labelling iff it has a sum labelling. *Proof.* In an α-labelling the nodes ≤ k form one colour L and the others H. Give x in L the own number k−f(x) and y in H the own number f(y)−k−1.
Then |f(y)−f(x)| = 1 + own(x) + own(y), so differences 1…m are sums 0…m−1. The formulas can be undone, with k = |L|−1. ∎

## 2. Words

Write P = u₀, u₁, …, u_{t}, u_{t+1}; u₀ and u_{t+1} are leaves of T (a tree with 2 or more nodes). A node u on P other than the two ends has two neighbours on P, so at most one neighbour v off P. That v has at most two further
neighbours w (its *children*). Each w has at most two further neighbours, and these are leaves, because they are already 3 steps from P. So what hangs at u is one of **eleven** things:

| letter | `e` | `a` | `b` | `c` | `d` | `f` | `g` | `h` | `i` | `j` | `k` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| leaves on each child of v | (no v) | (no child) | 0 | 0, 0 | 1 | 2 | 0, 1 | 0, 2 | 1, 1 | 1, 2 | 2, 2 |
| nodes, spine node included | 1 | 2 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 7 | 8 |

`k` is the full fork; the class uses the other **ten**. The first leaf u₀ is the **cap**. Each later spine node gets its letter. The word of (T, P) is w = v`e`: the letters of u₁…u_t, then `e` for the far end leaf u_{t+1}.
The tree has 1 + (sum of the node counts of the letters of w) nodes. Conversely every word over the ten letters ending in `e` is a tree of the class. (A one-node tree has the labelling 0 and needs no word.)

## 3. The parity property

T has the **parity property** when one colour has only nodes with an even number of edges, the other only nodes with an odd number, and m(m−1)/2 − l(l−1)/2 is odd, l being the size of the odd colour.

**Lemma 2** (Brinkmann et al. 2012, Theorem 1.1). Such a tree has no α-labelling.
*Proof.* In a sum labelling the sum of all edge sums is m(m−1)/2; counted node by node it is Σ (edges at x)·own(x). Mod 2 the even colour gives nothing and the odd colour gives Σ own(x) = l(l−1)/2. So m(m−1)/2 ≡ l(l−1)/2. ∎

**Lemma 3.** A tree of the class has the parity property iff its word is (`eb`)ˢ `e` `e` with **s odd**.
*Proof.* With at most 3 edges per node, the even colour has only nodes with exactly 2 edges and the odd colour nodes with 1 or 3. The leaf u₀ is in the odd colour, so u₁ is even, u₂ odd, and so on.
* A spine node in the even colour has 2 edges, both on P: letter `e`.
* A spine node u in the odd colour, not an end, has at least 2 edges, so 3: it has a neighbour v off P. v is even, so has 2 edges: one child w. w is odd, so has 1 or 3 edges. If 3, its two further neighbours are leaves in the even colour with 1 edge, impossible. So w is a leaf: letter `b`.
* u_{t+1} is a leaf, so odd: t is odd, t = 2s+1, and the letters are `e b e b … e`, then `e`. That is (`eb`)ˢ`ee`.

Conversely in such a word every node has the right number of edges for its colour. It remains to count. m = 4s+2. The even colour holds u₁, u₃, …, u_{2s+1} (s+1 nodes) and the s nodes v: 2s+1 nodes, so l = (4s+3) − (2s+1) = 2s+2.
m(m−1)/2 = (2s+1)(4s+1) is odd, and l(l−1)/2 = (s+1)(2s+1) has the parity of s+1. They differ exactly when s is odd. ∎

## 4. Rows, turning round, the ring join, the two ends

A **block** (p, w, q) is a sum labelling of the stretch with word w (w's spine nodes in a path, with their branches) in which the first spine node has own number p and the last spine node has own number
(size of its colour) − 1 − q. A **cap block** (w, q, r) is a sum labelling of the cap joined to the stretch w, in which the last spine node ends as before and the cap has own number r.
We call q the **place** where the last spine node ends.

**The table.** [`src/cubic3/k/rows10.txt.xz`](../../src/cubic3/k/rows10.txt.xz), **11,610 lines** (SHA-256 unpacked `96cf1cfe78b500891199af7373b361c9a26cfd77fea3ea1d25a9006fcd820081`), made by another unit of the project out of a big table of 4,818,423 lines
(scratch store `cubic3/three_steps_rows_29dec.txt.xz`, SHA-256 unpacked `282ef805c34c95f57945c4e486b1cc751a7f2f96afb52c6c48cbf1c5e66b8a92`); every one of the 11,610 is a line of the big one. The proof uses the small table only. The format:
`B p w q numbers` is a block, `T w q r numbers` a cap block. `numbers` are own numbers, listed: the cap (in `T` lines), then for each letter the spine node, then (unless the letter is `e`) v, then each child of v followed by its leaves,
the children in the order of the table in §2.

**The row check.** Build the tree of the line, colour it, and test: each colour is numbered exactly 0…size−1; the edge sums are exactly 0…(nodes−2); in a `B` line the first spine node's number is p; in a `T` line the cap's is r;
in both, the last spine node's number is (size of its colour) − 1 − q.

**Turning round.** Replacing every own number by (size of its colour) − 1 − (own number) turns edge sum s into m−1−s, so it gives a sum labelling again, and it swaps "own number p" with "place p". Reading the stretch backwards therefore gives:
(a) a block (p, w, q) is also a block (q, w reversed, p); (b) a cap block (w, q, r) is also a block (q, (w reversed)`e`, r): the old last spine node is now first, with own number q, and the old cap is the last spine node, a node carrying nothing (`e`), at place r. ∎

The **blocks** used below are the table's blocks, both ways round, and its cap blocks turned; the **cap blocks** are the table's.

**Ring join** (Younso, hexagon 2611.01156). Let a tree S have a sum labelling whose last spine node x ends on place q, and let (q, w, q′) be a block with first spine node f. Joining x to f by a new edge gives a sum labelling of the longer tree, ending on place q′.
*Proof.* Let E be x's colour in S and F the other (F may be empty), so own(x) = |E|−1−q. f goes into colour F. Add |F| to the own numbers of the block's nodes of f's colour and |E| to those of its other colour: each colour is again numbered 0, 1, ….
The block's edge sums rise by |E|+|F|, the number I of nodes of S, so they are I, I+1, …; S has 0…I−2. The new edge has sum (|E|−1−q) + (|F|+q) = I−1. The block's last spine node keeps its distance from the top of its colour. ∎

**The two ends.** A **chain** starts with the cap alone (one node, own number 0: place 0) or with a cap block, and goes on by ring joins, each with block entry p = the current place. It *spells* the blocks' words written one after another.
The far end needs nothing extra: the last letter `e` is the far leaf u_{t+1}, a spine node carrying nothing and with no later neighbour. So **a chain spelling w = v`e` is a sum labelling of the tree of w**, hence (Lemma 1) an α-labelling. No other join is used.

## 5. Reading a word letter by letter

A **configuration** is either *done q* (a chain built so far ends exactly here, on place q) or *open (h, u)*: a block with entry h (a number p, or "cap") is part way, u has been read of it (u not empty unless h = cap), and some block with entry h has u as a proper beginning.
The start set is S₀ = {done 0, open (cap, empty)}.

**Step.** To read a letter λ from a set S, take as sources every open (h, u) in S, and (p, empty) for every done p in S. For each source (h, u): if some block with entry h has uλ as a proper beginning, put open (h, uλ) into the new set; for every q such that (h, uλ, q) is a block (cap block for h = cap), put done q in.

**Lemma 4.** (a) If reading v and then `e` from S₀ gives a set containing a done, then some chain spells v`e`. (b) A larger set S gives a larger (or equal) new set.
*Proof.* (a) By induction on the letters, each configuration is produced only as described by a chain. (b) Every clause asks only for the presence of members of S. ∎

**Parity state.** To know whether v can still be a parity word, keep κ(v): start *A-even*. In A-x the letter `e` leads to B-x; in B-x the letter `b` leads to A-(x with the opposite parity); every other letter leads to *never*, which stays.
So κ(v) = B-odd iff v = (`eb`)ˢ`e` with s odd, that is, iff v`e` is a parity word (Lemma 3).

**States.** After v, let n(v) = 1 + the node counts of v's letters; the tree of v`e` has n(v)+1 nodes. The state of v is (S(v), κ(v), min(22, n(v))). It is **good** if reading `e` from S gives a done, or n ≤ 21, or κ = B-odd.
(S′, κ′, n′) **covers** (S, κ, n) if S′ ⊆ S, n′ ≥ n, and κ′ = κ or κ′ = never.

**Lemma 5** (the dropping rule). Let a family 𝓕 of states contain a state covering that of the empty word, contain only good states, and, for each member and each letter, contain a state covering the successor. Then every word v`e` over the ten letters is spelled by a chain, or its tree has at most 22 nodes, or it is a parity word.
*Proof.* Covering passes to successors: the sets by Lemma 4(b); n because both gain the same number of nodes (and the cap at 22 keeps the order); κ because equal kinds stay equal and *never* stays *never*. Covering is also transitive.
So by induction on v the state of every v is covered by some member (S′, κ′, n′). That member is good. If reading `e` from S′ gives a done, so does reading it from S(v) (Lemma 4(b)). If n′ ≤ 21 then n(v) ≤ n′ ≤ 21, and the tree of v`e` has at most 22 nodes. If κ′ = B-odd then κ′ is not *never*, so κ(v) = κ′. ∎

(n′ ≥ n cannot be dropped: a state with fewer nodes may be good only because it is small. Keeping only states that are not covered is the antichain method of De Wulf, Doyen, Henzinger and Raskin, CAV 2006.)

## 6. Conclusion

**Proof of the theorem.** Parity trees have no α-labelling (Lemma 2). Take any other tree of the class and a word v`e` of it (§2). If it has 23 nodes or more, Machine Lemma A with Lemmas 5 and 4(a) gives a chain, hence an α-labelling (§4).
If it has at most 22, Machine Lemma B gives an α-labelling unless the tree is one of the five, which have none. ∎

**The five trees.** Each is given by one word; the other words of the same tree come from other choices of spine.

| word | nodes | the same tree also reads | edges (nodes numbered from the cap) |
|---|---|---|---|
| `abee` | 8 | `ecee`, `ebae`, `ie` | 0–1, 1–2, 1–3, 3–4, 4–5, 3–6, 6–7 |
| `acee` | 9 | `abae`, `ecae`, `je` | 0–1, 1–2, 1–3, 3–4, 4–5, 4–6, 3–7, 7–8 |
| `acae` | 10 | (no other) | 0–1, 1–2, 1–3, 3–4, 4–5, 4–6, 3–7, 7–8, 7–9 |
| `aceee` | 10 | `eecae`, `adae` | 0–1, 1–2, 1–3, 3–4, 4–5, 4–6, 3–7, 7–8, 8–9 |
| `acbee` | 12 | `aiae`, `ebcae` | 0–1, 1–2, 1–3, 3–4, 4–5, 4–6, 3–7, 7–8, 8–9, 7–10, 10–11 |

All five are lobsters. (The words `ie`, `je` use 3-step letters only because the spine was chosen badly.)

## 7. The two machine lemmas

**Machine Lemma A.** With the blocks of §4, a family 𝓕 as in Lemma 5 exists.
*The check:* start with the state of the empty word; take the states one at a time, smallest sets first; for each, form its ten successors; keep a successor unless a state already kept covers it; test every kept state for goodness. The run ends when nothing is left to take. All kept states then form 𝓕.
To make it small, open configurations with the same remaining continuations (the same exit places after every further word) are treated as one; they behave the same under every step.
Reader B's program ([`walk.cpp`](../../tools/meet/referee/work_three_steps_B/walk.cpp)) on the small table: **246,200 states kept, 0 bad**; 4,397 classes of open configurations; 2 seconds on 4 cores. On the big table, run first: 4,569,250 states, 0 bad. (Which states are kept depends on the order, so counts differ between programs.)

**Machine Lemma B.** Every tree of the class with at most 22 nodes has an α-labelling, except the five of §6 and the parity trees of 7 and 15 nodes, which have none.
*The check:* form every word v`e` over the ten letters whose tree has at most 22 nodes (2,327,936 words, 366,268 different trees); on each tree run a complete search for a sum labelling (number the nodes one by one in breadth-first order, never repeating a number in a colour or an edge sum); test each labelling found.
The table is not used. Reader B's program ([`small.cpp`](../../tools/meet/referee/work_three_steps_B/small.cpp)): exactly seven trees without a labelling, the five and `ebee`, `ebebebee`.

**What is by hand and what is machine only.** By hand: Lemmas 1 to 5 and the theorem from the two machine lemmas; also the words in `e`, `a` alone, which are caterpillars (Rosa 1967: all have α-labellings; Classical). Machine only: the rows exist; Machine Lemmas A and B.
No further letter set was settled by hand.

**The size of the table.** 11,610 rows, 87 KB packed; small enough to commit. It was not shown to be a minimum.

## 8. Reader B's check, credits, words

Reader B's two programs were written without opening any program of the author or of referee A (the result page and referee A's report had been read). The small table came afterwards, from the other unit, and was run through the same unchanged check.

```sh
W=tools/meet/referee/work_three_steps_B
g++ -O3 -march=native -std=c++17 -pthread -o $W/walk $W/walk.cpp && g++ -O3 -march=native -std=c++17 -pthread -o $W/small $W/small.cpp
xz -dc src/cubic3/k/rows10.txt.xz > rows10.txt && $W/walk rows10.txt x      # every row (0 wrong), then Lemma A; seconds
$W/small 22                                                                # Lemma B; 2 minutes, 4 cores
```

The same `walk` was also run on the big table from the scratch store: 4,818,423 rows, 0 wrong, largest place 18; closed, 0 bad; about 2 minutes on 4 cores.

Credits: ring step, Younso (2611.01156); antichains, De Wulf et al. (2006); parity criterion, Brinkmann et al. (2012).

| Handle | Plain meaning | Example |
|---|---|---|
| spine, cap | the path the tree is read along; its first leaf | §2 |
| letter, word | what hangs on one spine node; the letters in order | `ae` is a path of 2 nodes hung at the middle of a path of 3 |
| own number | a node's number counted within its colour | §1 |
| block, row, place | a labelled stretch of spine; a line of the table; how far from the top of its colour its last spine node is | `B 0 b 1 0 0 1` |
| chain, configuration, state | blocks joined in a row; where one reading of the word may stand; all of those together, with kind and size | §5 |

If the eleventh letter `k` is added: the letter set, the table of rows, the list of exceptions and the threshold of Machine Lemma B change. Lemmas 1 to 5 and the ring join stay as written.
