# α-labellings of trees with at most 3 edges per node, within 3 steps of a path (reader B, 29 Dec 2026)

**Status: Proved** (computer-assisted; README §43.7; referee A stood, reader B passed, the helm read it and reran the whole check).
**Reader B's check: passed** (command in §8). Computer-assisted: the proof uses a table of labelled stretches and two finite checks (§7). This page is meant to be read on its own.

**Theorem.** Let T be a tree with at most 3 edges per node that has a path P such that every node is within 3 steps of P. Then **T has an α-labelling exactly when it does not have the parity property (§3) and is not one of five trees**,
with 8, 9, 10, 10 and 12 nodes (§6, picture). The trees of the class with the parity property are those of §3, with 7, 15, 23, 31, … nodes.
There is no further condition on P, and one such path is enough.

For this class, the maximum-degree-3 half of Question 6.2, part 1, of Brinkmann, Crevals, Mélot, Rylands and Steffen (2012: for large trees of maximum degree 3, is the parity property the only obstacle?) has the answer yes, from 13 nodes on.

![the eleven things that may hang on a spine node](../../figures/cubic3_eleven_letters.png)

## 1. α-labellings as numbers inside each colour

A tree with m edges has m+1 nodes. A *graceful labelling* numbers the nodes 0…m, each once, so that the differences along the edges are 1…m, each once. It is an *α-labelling* if some k lies between the two
ends of every edge (one end ≤ k, the other > k).

Colour the nodes in two colours so that every edge joins two different colours. A **sum labelling** numbers each colour separately, 0, 1, …, size−1, so that the sums along the edges are 0, 1, …, m−1, each once.
A node's number in it is its *own number*.

**Lemma 1.** T has an α-labelling iff it has a sum labelling. *Proof.* In an α-labelling every edge joins a node ≤ k to a node > k, so (T being connected) the nodes ≤ k form one colour L and the others H. Give x in L the own number k−f(x) and y in H the own number f(y)−k−1.
Then |f(y)−f(x)| = 1 + own(x) + own(y), so differences 1…m are sums 0…m−1. The formulas can be undone, with k = |L|−1. ∎

## 2. Words

A one-node tree has the labelling 0. Otherwise lengthen P at both ends until it runs from a leaf to a leaf; every node is still within 3 steps of it. Call it the *spine*, P = u₀, u₁, …, u_t, u_{t+1}; u₀ and u_{t+1} are leaves of T.
A node u on P other than the two ends has two neighbours on P, so at most one neighbour v off P. That v has at most two further neighbours w (its *children*). Each w has at most two further neighbours, and these are leaves,
because they are already 3 steps from P. So u carries either nothing, or v with at most two children each carrying 0, 1 or 2 leaves: **eleven** things in all (1 with no v; 1 with no child; 3 with one child; 6 with two).

| letter | `e` | `a` | `b` | `c` | `d` | `f` | `g` | `h` | `i` | `j` | `k` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| leaves on each child of v | (no v) | (no child) | 0 | 0, 0 | 1 | 2 | 0, 1 | 0, 2 | 1, 1 | 1, 2 | 2, 2 |
| nodes, spine node included | 1 | 2 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 7 | 8 |

`k` is the **full fork**. The first leaf u₀ is the **cap**. Each later spine node gets its letter. The word of (T, P) is w = v`e`: the letters of u₁…u_t, then `e` for the far end leaf u_{t+1}.
The tree has 1 + (sum of the node counts of the letters of w) nodes. Conversely every word over the eleven letters ending in `e` is a tree of the class.

## 3. The parity property

T has the **parity property** when one colour has only nodes with an even number of edges, the other only nodes with an odd number, and m(m−1)/2 − l(l−1)/2 is odd, l being the size of the odd colour.

**Lemma 2** (Brinkmann et al. 2012, Theorem 1.1). Such a tree has no α-labelling.
*Proof.* In a sum labelling the sum of all edge sums is m(m−1)/2; counted node by node it is Σ (edges at x)·own(x). Mod 2 the even colour gives nothing and the odd colour gives Σ own(x) = l(l−1)/2. So m(m−1)/2 ≡ l(l−1)/2. ∎

**Lemma 3.** A tree of the class with 2 or more nodes has the parity property iff its word is (`eb`)ˢ `e` `e` with **s odd**.
*Proof.* With at most 3 edges per node, the even colour has only nodes with exactly 2 edges and the odd colour nodes with 1 or 3. The leaf u₀ is in the odd colour, so u₁ is even, u₂ odd, and so on.
* A spine node in the even colour has 2 edges, both on P: letter `e`.
* A spine node u in the odd colour, not an end, has at least 2 edges, so 3: it has a neighbour v off P. v is even, so has 2 edges: exactly one child w (this rules out the two-children letters, `k` among them). w is odd, so has 1 or 3 edges. If 3, its two further neighbours are leaves in the even colour with 1 edge, impossible. So w is a leaf: letter `b`.
* u_{t+1} is a leaf, so odd: t is odd, t = 2s+1, and the letters are `e b e b … e`, then `e`. That is (`eb`)ˢ`ee`.

Conversely in such a word every node has the right number of edges for its colour. It remains to count. m = 4s+2. The even colour holds u₁, u₃, …, u_{2s+1} (s+1 nodes) and the s nodes v: 2s+1 nodes, so l = (4s+3) − (2s+1) = 2s+2.
m(m−1)/2 = (2s+1)(4s+1) is odd, and l(l−1)/2 = (s+1)(2s+1) has the parity of s+1. They differ exactly when s is odd. ∎

## 4. Rows, turning round, the ring join, the two ends

A **block** (p, w, q) is a sum labelling of the stretch with word w (w's spine nodes in a path, with what they carry) in which the first spine node has own number p and the last spine node has own number
(size of its colour) − 1 − q. A **cap block** (w, q, r) is a sum labelling of the cap joined to the stretch w, in which the last spine node ends as before and the cap has own number r.
We call q the **place** where the last spine node ends.

**The table.** [`src/cubic3/k/rows11.txt.xz`](../../src/cubic3/k/rows11.txt.xz), **17,610 lines**: 12,770 blocks and 4,840 cap blocks (SHA-256 unpacked `42113d2acfff6790428ef90f0c134d9e599cae7d0e18a9c142773091bd01d07b`). The format:
`B p w q numbers` is a block, `T w q r numbers` a cap block. `numbers` are own numbers, listed: the cap (in `T` lines), then for each letter the spine node, then (unless the letter is `e`) v, then each child of v followed by its leaves,
the children in the order of the table in §2.

**The row check.** Build the tree of the line, colour it, and test: each colour is numbered exactly 0…size−1; the edge sums are exactly 0…(nodes−2); in a `B` line the first spine node's number is p; in a `T` line the cap's is r;
in both, the last spine node's number is (size of its colour) − 1 − q.

**Turning round.** Replacing every own number by (size of its colour) − 1 − (own number) turns edge sum s into m−1−s, so it gives a sum labelling again, and it swaps "own number p" with "place p". What a spine node carries is not changed by reading the stretch backwards, so:
(a) a block (p, w, q) is also a block (q, w reversed, p); (b) a cap block (w, q, r) is also a block (q, (w reversed)`e`, r): the old last spine node is now first, with own number q, and the old cap is the last spine node, a node carrying nothing (`e`), at place r. ∎

The **blocks** used below are the table's blocks, both ways round, and its cap blocks turned; the **cap blocks** are the table's.

**Ring join** (Younso, hexagon 2611.01156). Let a tree S have a sum labelling whose last spine node x ends on place q, and let (q, w, q′) be a block with first spine node y. Joining x to y by a new edge gives a sum labelling of the longer tree, ending on place q′.
*Proof.* Let E be x's colour in S and F the other (F may be empty), so own(x) = |E|−1−q. y goes into colour F. Add |F| to the own numbers of the block's nodes of y's colour and |E| to those of its other colour: each colour is again numbered 0, 1, ….
The block's edge sums rise by |E|+|F|, the number I of nodes of S, so they are I, I+1, …; S has 0…I−2. The new edge has sum (|E|−1−q) + (|F|+q) = I−1. The block's last spine node keeps its distance from the top of its colour. ∎

**The two ends.** A **chain** starts with the cap alone (one node, own number 0: place 0) or with a cap block, and goes on by ring joins, each with a block whose p is the current place. It *spells* the blocks' words written one after another.
The far end needs nothing extra: the last letter `e` is the far leaf u_{t+1}, a spine node carrying nothing and with no later neighbour. So **a chain spelling w = v`e` is a sum labelling of the tree of w**, hence (Lemma 1) an α-labelling. No other join is used.

## 5. Reading a word letter by letter

The **entry** h of a block is its number p, or "cap" for a cap block. A **source** (h, u) means: a block with entry h has been read as far as u (u may be empty). A state of the reading is a set S of sources. It starts as
S₀ = {(0, empty), (cap, empty)}.

**Step** by a letter λ: the new set holds, for every source (h, u) in S,
* (h, uλ), if some block with entry h has uλ as a proper beginning of its word;
* (q, empty), for every q such that (h, uλ, q) is a block (a cap block when h = cap).

We say S **can finish** if for some (h, u) in S and some q, (h, u`e`, q) is a block.

**Lemma 4.** (a) If S(v), the set after reading v from S₀, can finish, then some chain spells v`e`. (b) A larger set S gives a larger (or equal) new set, and can finish whenever the smaller one can.
*Proof.* (a) By induction on the letters: (h, u) in S(v) means v = v′u, where for a number h some chain spells v′ and ends on place h (the cap alone, for v′ empty and h = 0), and for h = cap v′ is empty. The step keeps this true. Finishing by the block (h, u`e`, q) then completes a chain spelling v`e`. (b) Every clause asks only for the presence of members of S. ∎

**Parity state.** To know whether v`e` can still be a parity word, keep κ(v): start *A-even*. In A-x the letter `e` leads to B-x; in B-x the letter `b` leads to A-(x with the opposite parity); every other letter leads to *never*, which stays.
So κ(v) = B-odd iff v = (`eb`)ˢ`e` with s odd, that is, iff v`e` is a parity word (Lemma 3).

**States.** After v, let n(v) = 1 + the node counts of v's letters; the tree of v`e` has n(v)+1 nodes. The state of v is (S(v), κ(v), min(22, n(v))). It is **good** if S can finish, or n ≤ 21, or κ = B-odd.
(S′, κ′, n′) **covers** (S, κ, n) if S′ ⊆ S, n′ ≥ n, and κ′ = κ or κ′ = never.

**Lemma 5** (the dropping rule). Let a family 𝓕 of states contain a state covering that of the empty word, contain only good states, and, for each member and each letter, contain a state covering the successor. Then every word v`e` over the eleven letters is spelled by a chain, or its tree has at most 22 nodes, or it is a parity word.
*Proof.* Covering passes to successors: the sets by Lemma 4(b); n because both gain the same number of nodes (up to 8, for `k`) and the cap at 22 keeps the order; κ because equal kinds stay equal and *never* stays *never*. Covering is also transitive.
So by induction on v the state of every v is covered by some member (S′, κ′, n′). That member is good. If S′ can finish, so can S(v) (Lemma 4(b)). If n′ ≤ 21 then n(v) ≤ n′ ≤ 21, and the tree of v`e` has at most 22 nodes. If κ′ = B-odd then κ′ is not *never*, so κ(v) = κ′. ∎

(n′ ≥ n cannot be dropped: a state with fewer nodes may be good only because it is small. Keeping only states that are not covered is the antichain method of De Wulf, Doyen, Henzinger and Raskin, CAV 2006.)

## 6. Conclusion

**Proof of the theorem.** Parity trees have no α-labelling (Lemma 2). Take any other tree of the class with 2 or more nodes, and a word v`e` of it (§2). If it has 23 nodes or more, Machine Lemma A with Lemmas 5 and 4(a) gives a chain, hence an α-labelling (§4).
If it has at most 22, Machine Lemma B gives an α-labelling unless the tree is one of the five, which have none. (A tree that is not a parity tree has no parity word, by Lemma 3.) ∎

**The five trees.** Each is named by one word; the other words of the same tree come from other choices of spine.

| word | nodes | the same tree also reads | edges (nodes numbered from the cap) |
|---|---|---|---|
| `abee` | 8 | `ebae`, `ecee`, `ie` | 0–1, 1–2, 1–3, 3–4, 4–5, 3–6, 6–7 |
| `acee` | 9 | `abae`, `ecae`, `je` | 0–1, 1–2, 1–3, 3–4, 4–5, 4–6, 3–7, 7–8 |
| `acae` | 10 | `ke` | 0–1, 1–2, 1–3, 3–4, 4–5, 4–6, 3–7, 7–8, 7–9 |
| `aceee` | 10 | `eecae`, `adae` | 0–1, 1–2, 1–3, 3–4, 4–5, 4–6, 3–7, 7–8, 8–9 |
| `acbee` | 12 | `ebcae`, `aiae`, `ekee` | 0–1, 1–2, 1–3, 3–4, 4–5, 4–6, 3–7, 7–8, 8–9, 7–10, 10–11 |

All five are lobsters.

![the five trees](../../figures/cubic3_eleven_exceptions.png)

## 7. The two machine lemmas

**Machine Lemma A.** With the blocks of §4, a family 𝓕 as in Lemma 5 exists.
*The check:* start with the state of the empty word; take the states one at a time, smallest sets first; for each, form its eleven successors; keep a successor unless a state already kept covers it; test every kept state for goodness. The run ends when nothing is left to take. All kept states then form 𝓕.
To make it small, two sources are treated as one when they have the same future: for every letter λ the same set of q with (h, uλ, q) a block, and, after λ, again the same future. They behave the same under every step and in "can finish". The source (q, empty) added by a step is replaced by its class like any other.
Reader B's program ([`walk.cpp`](../../tools/meet/referee/work_three_steps_k_B/walk.cpp)): 35,220 blocks, largest place 14, 4,526 classes of sources; **404,660 states kept, 0 bad**. (Which states are kept depends on the order, so counts differ between programs.)
*Control:* with every row containing `k` removed, the same walk fails, first at the word `kfke`.

**Machine Lemma B.** Every tree of the class with at most 22 nodes has an α-labelling, except the five of §6 and the parity trees of 7 and 15 nodes, which have none.
*The check:* form every word v`e` over the eleven letters whose tree has at most 22 nodes (2,370,511 words, 368,386 different trees of 2 to 22 nodes); for each tree find a sum labelling and test it, or run a complete search (number the nodes one by one in breadth-first order, never repeating a number in a colour or an edge sum) to its end.
The table is not used. Reader B's program ([`small.cpp`](../../tools/meet/referee/work_three_steps_k_B/small.cpp)): exactly seven trees without a labelling, the five and `ebee`, `ebebebee`. (To find labellings faster it also tries swapping numbers inside a colour; "there is none" comes only from the complete search.)

**What is by hand and what is machine only.** By hand: Lemmas 1 to 5 and the theorem from the two machine lemmas; also the words in `e`, `a` alone, which are caterpillars (Rosa 1967: all have α-labellings; Classical).
**Machine only: that the rows exist, Machine Lemma A, and Machine Lemma B.** None of the three was replaced by a written argument.

The same theorem for the ten letters without `k` is in [`cubic_three_steps_one_file_B.md`](cubic_three_steps_one_file_B.md). Adding `k` changes the letter set, the table and the other words of the five trees (`ie`, `je`, `ke`, `aiae`, `ekee`); the five trees, the parity trees and the bound of 22 nodes stay the same.

## 8. Reader B's check, credits, words

The two programs were written from this text, without opening any program of the author or of referee A (the result page, referee A's report and the ten-letter proof file had been read; the table is the author's and is checked row by row). One command, about 3 minutes on 4 cores, no scratch store:

```sh
sh tools/meet/referee/work_three_steps_k_B/run.sh
```

It checks all 17,610 rows (0 wrong), both ways round; runs Machine Lemma A; builds **1,000 whole trees** of 23 to 1,002 nodes (51% of letters `k`) from the rows by ring joins and tests each from the definition of an α-labelling (0 wrong, 0 not spelled); runs the control; runs Machine Lemma B. Output: [`result.txt`](../../tools/meet/referee/work_three_steps_k_B/result.txt).

Credits: ring step, Younso (2611.01156); antichains, De Wulf et al. (2006); parity criterion, Brinkmann et al. (2012).

| Handle | Plain meaning | Example |
|---|---|---|
| spine, cap | the path the tree is read along; its first leaf | §2 |
| letter, word | what hangs on one spine node; the letters in order | `ae` is a path of 2 nodes hung at the middle of a path of 3 |
| own number | a node's number counted within its colour | §1 |
| block, row, place | a labelled stretch of spine; a line of the table; how far from the top of its colour its last spine node is | `B 0 b 1 0 0 1` |
| chain, source, state | blocks joined in a row; one block part way through; all of those together, with kind and size | §5 |
