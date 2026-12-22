# Younso's preprints, read against this notebook

22 December 2026. One reader. Papers were treated as data; none is in the repository.

## What was found

1. **Younso's degree 3 lobster paper is our spine theorem's older cousin.** [2611.01156v1](https://hexagonmath.org/2611.01156v1) (27 Nov) builds the tree along a spine, wraps labeled blocks by one ring lemma, and closes a finite table by computer. That is the method of [README §35](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#35-rings-with-bushes-long-spines-as-a-finite-check). It covers four of our eight bushes, at depths 0 to 3. The other four bushes are not there.
2. **The exact depth law of [README §35](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#35-rings-with-bushes-long-spines-as-a-finite-check) is already in print.** It is the "tip identity", Lemma 2 of [2612.01789v4](https://hexagonmath.org/2612.01789v4) (13 Dec), pp. 4–5, in other letters. [README §35](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#35-rings-with-bushes-long-spines-as-a-finite-check) should credit it.
3. **The two-bracket step of [README §33](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#33-two-brackets-at-a-time-the-jump-graph-is-connected-in-steps-of-two) has a stronger relative** in [2612.01471v1](https://hexagonmath.org/2612.01471v1) (12 Dec): the second bracket moved can always be the one of length 1. [README §33](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#33-two-brackets-at-a-time-the-jump-graph-is-connected-in-steps-of-two) should cite it.
4. **The degree 4 lobster claim is not Younso's.** The snippet comes from an issue in someone else's GitHub repository. No degree 4 lobster paper by Younso is on the site.
5. **No paper I read handles a hub between big branches by a bounded state.** The degree 3 paper says why: a second attachment node sinks with every ring. That is the wall we hit too.
6. **A small new check.** That paper leaves open whether rows of length 3, 4 or 5 could suffice. For 3 and 4 my program says no (one program, not refereed). Length 5 stays undecided.

The hexagonmath host marks every one of these papers "Primarily AI-generated text, Human understanding: no parts". None is peer reviewed. "They" below means the author.

## 0. What was opened

The author's listing has 27 works. The ones on graceful trees are below; the rest (Collatz, abc, Beal, bimagic squares, matroids) I saw as titles or abstracts only.

| Paper | Date | Read in full? |
|---|---|---|
| [2611.01141v1](https://hexagonmath.org/2611.01141v1), many leaves | 25 Nov, posted 27 Nov | **Yes** (5 pp) |
| [2611.01156v1](https://hexagonmath.org/2611.01156v1), lobsters of degree 3 | 27 Nov | **Yes** (7 pp); its table and Lean files not seen |
| [2612.01470v1](https://hexagonmath.org/2612.01470v1), an edge at both ends | 12 Dec | **Yes** (5 pp) |
| [2612.01471v1](https://hexagonmath.org/2612.01471v1), moves between graceful trees | 12 Dec | **Yes** (5 pp) |
| [2612.01472v1](https://hexagonmath.org/2612.01472v1), modular leaf | 12 Dec | **Yes** (3 pp) |
| [2612.01473v1](https://hexagonmath.org/2612.01473v1), leaf insertion fails | 12 Dec | **Yes** (3 pp) |
| [2612.01478v1](https://hexagonmath.org/2612.01478v1), long paths | 12 Dec | **Yes** (8 pp); supplement and Lean not opened |
| [2612.01789v4](https://hexagonmath.org/2612.01789v4), all large trees | 13 Dec | **No**: pp. 1–7 of 79 by me; the rest through [an earlier reader's notes](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/notes/papers_read_8.md) |
| [2612.01813v1](https://hexagonmath.org/2612.01813v1), fewer leaves | 13 Dec | **Yes** (10 pp); packing estimates not checked |
| [2612.01814v1](https://hexagonmath.org/2612.01814v1), doubling | 13 Dec | **Yes** (6 pp) |
| [2612.01815v1](https://hexagonmath.org/2612.01815v1), completing partial lines | 13 Dec | **Yes** (5 pp) |
| [2612.01855v1](https://hexagonmath.org/2612.01855v1), o(m) extra leaves | 14 Dec | **Yes** (12 pp); estimates not checked |
| [2612.01856v1](https://hexagonmath.org/2612.01856v1), bounded repair | 14 Dec | **Yes** (5 pp) |
| [2612.01858v1](https://hexagonmath.org/2612.01858v1), counting by determinants | 14 Dec | **Yes** (7 pp) |
| [2612.02571v1](https://hexagonmath.org/2612.02571v1), reflections | 16 Dec | **Yes** (7 pp) |
| [2612.02566v1](https://hexagonmath.org/2612.02566v1), [2612.02567v1](https://hexagonmath.org/2612.02567v1), [2612.02570v1](https://hexagonmath.org/2612.02570v1) | 16 Dec | **No**: opening sections and results only |

Two corrections to the brief. [LITERATURE.md](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/LITERATURE.md) did not mention 2611.01141; [the lit5 report](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/attack2/explore/lit5/REPORT.md) does. The degree 4 claim is issue 59, "Bermond's Lobster Conjecture: maximum degree four", in the GitHub repository `sparklesviii23/solved-conjectures`. I saw it only as search snippets. It credits Younso for degree 3 and claims a finite certificate. Treat it as unverified.

## 1. Statements and arguments

### 2611.01156v1, the degree 3 lobsters

**Theorem 1.** "Every finite lobster of maximum degree at most three is graceful."

**The word.** A longest path is the spine. Each inner spine node carries one of four bushes: 0 = `()`, L = `(())`, P = `((()))`, C = `((()()))` in our writing. So a tree is a word over {0, L, P, C}, with a leaf cap at each end.

**The state.** One number, the *port* s in {0,1,2,3}. The unfinished tree has labels 0..I−1, and its exit node has label s or I−1−s.

**A row (a, w, b, f).** A block for the word w. Its nodes split into two colour classes D and H, with the first spine node e in H. Each class is numbered from 0 by f, so that the sums f(u)+f(v) over the block's edges are exactly 0..B−2. The entry has f(e) = a. The exit t has f(t) = |X|−1−b, X being its class. The row takes port a to port b.

**Lemma 2 (their ring lemma).** Let k = |D|.
* A node v of D gets k−1−f(v).
* An old node with label g gets k+g.
* A node v of H gets k+I+f(v).

The block's brackets then have lengths I+1+f(u)+f(v), all longer than the bridge. The bridge has length exactly I, and the old brackets keep 1..I−1. So the result is graceful.

**The table.** 6,104 rows of word length at most 6: 492 start rows and 5,612 extension rows. A subset construction checks that every word is accepted: 278,215 states, 1,112,860 transitions. A second automaton with 175,472 subsets repeats the check.

**By hand:** the encoding, Lemma 2, the induction. **By computer:** the rows and the closure. A Lean version is claimed.

**Is it complete?** I could follow every step, given the table. The table is not in the paper or in the site's source file, and its Zenodo host is not reachable from here. So I have not checked the rows. What I did check, with [`rows.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_younso/rows.cpp), which lists rows from the definitions:

| Longest row allowed | Their paper | My program: transitions | My program: word not served |
|---|---|---|---|
| 1 | rejects `0C0` | 27 | `0C0` |
| 2 | complete table, 170 transitions, rejects `0CL` | 170 | `0CL` |
| 3 | their table rejects `LLLP0`; other rows left open | 842 | `LLLP0` |
| 4 | their table rejects `00C0LC0`; other rows left open | at least 4,134 | `00C0LC0` |
| 5 | their table rejects `LLCL0CL`; other rows left open | at least 18,340 | undecided |

In rows 1 to 4 the rejection holds for *every* table with ports 0 to 3. At length 4, 35 searches were cut short; the word still fails if all 35 are counted as successes. **Observation**, one program: rows of length 5 or more are needed.

### 2611.01141v1 and 2612.01813v1, many leaves

**2611.01141, Theorem 1.** Take a tree H on n nodes and hang any prescribed numbers of leaves on it. If the result has at least 3,955,201·n⁷ edges, it is graceful. The proof keeps edge lengths equal to labels from a root at 0 and adds leaves in pairs x, p−x. The key modular constructions are handed to Lean modules that I did not open, and there I could not follow it.

**2612.01813.** The bound drops to n²·min(2³⁵, 2²⁵⌊log₂ 2n⌋). Theorem 2: two different nodes with at least 16,000n new leaves each are enough. So a tree that is not graceful, if there is one, with N edges has more than √(2N)/2¹⁸ inner nodes. This is a hand proof. I followed its plan and did not check the dense packing in its §§5–7.

### 2612.01478v1, long paths

* **Theorem 1.** Replace up to six chosen edges by paths of independent lengths. All but finitely many of the resulting trees are graceful.
* **Theorem 2.** Join h small trees (at most b nodes each) to a central tree by long arms. If the arms are long enough, L ≥ 80D + F(b), with D their spread, the tree is graceful. The bound does not depend on h.
* **Theorem 3.** An exact Euler trail test for inserting equal even paths at a cut.
* **Theorems 4, 5.** For certain patterns of long arms along a spine, or of ordered branches, all but finitely many trees have a throat labeling.

The proofs here are sketches that lean on a supplement and Lean. I could not judge them complete from the paper.

### 2612.01789v4, all large trees

**Claim:** there is an n₀, not given, such that every tree on at least n₀ nodes is graceful. Read only in part, so no judgement of mine. The earlier reader found it not written at a level a referee could check line by line.

**Lemma 2, the tip identity.** Take a line with a throat, l₁ and l₂ nodes on its sides, a nodes in all, and z(v) = number of nodes between v and the throat. Then Σ(deg v − 2)·z(v) = 1 − ½(a + (l₁−l₂)²). The hand proof is short and complete.

### The other papers

| Paper | Main statement | Argument |
|---|---|---|
| [01470](https://hexagonmath.org/2612.01470v1) | With enough leaves (17m at u and at v, deg−1 elsewhere), edge uv can hold both ends 0 and M exactly when M is even or the even-degree nodes are not just {u,v} | hand; followed |
| [01471](https://hexagonmath.org/2612.01471v1) | On fixed slots, all graceful trees are joined by moves that change at most one bracket longer than 1, and possibly the bracket of length 1. The longest brackets can be frozen. At most 2d−1 moves, d = number of unfrozen lengths | hand; followed |
| [01472](https://hexagonmath.org/2612.01472v1) | A leaf can be added at any node modulo 2m+1, in exactly one way | hand; followed |
| [01473](https://hexagonmath.org/2612.01473v1) | A family where a new leaf fits no slot for the given labeling; two swaps repair it | hand; followed |
| [01814](https://hexagonmath.org/2612.01814v1) | A graceful tree on ⌈n/2⌉ nodes doubles to one on n nodes, but its shape is not chosen. §5 asks for the chosen shape | hand, plus a computer check to 16 nodes |
| [01815](https://hexagonmath.org/2612.01815v1) | When a partial line on fixed slots can be completed to some graceful tree | hand; followed |
| [01855](https://hexagonmath.org/2612.01855v1) | Every tree with m edges becomes graceful after adding o(m) leaves | hand; estimates not checked |
| [01856](https://hexagonmath.org/2612.01856v1) | Add b nodes with prescribed old parents: at most 9b old brackets change if 54(b+p) ≤ N, p the number of parents. The old tree's shape changes | hand; followed |
| [01858](https://hexagonmath.org/2612.01858v1) | Counts by determinants; parity rules for the degrees at 0 and m | hand; followed |
| [02571](https://hexagonmath.org/2612.02571v1) | Edges reflected x → m−x: these families are joined by two-edge steps | hand; followed |

## 2. Dictionary

| This notebook | Younso | Same? |
|---|---|---|
| throat | the cut between low and high labels | same |
| core | old tree, "unfinished labeled prefix" | same role; see the note below |
| block, piece | block; the word w of a row | same |
| ring | one extension row, applied by Lemma 2 | same brackets, laid in the other order |
| depth t | port s | both count nodes from the attachment slot; our depth is taken from the throat, theirs from an end of the old tree |
| gluing lemma | Lemma 2 at port 0 | ours is the port 0 case |
| last piece (no throat needed) | start row S | same piece |
| first piece | finish row F, holding the right cap | same piece |
| letters left over at the end | the acceptance test of the subset automaton | same job |
| sorted-gap insert | insertion at a regular cut; the suffix criterion | same statement |
| v on slot 0 | root at zero; port 0; "extreme rank" | same |
| bushes of at most 3 nodes | letters 0, L, P, C | they have 4 of our 8 |

**The order.** They build outward: the finished tree sits inside, and each new block wraps round it. We build inward: each new ring goes into the throat of the older one. Reverse the word and one becomes the other. In both, only the innermost piece needs no throat.

## 3. Overlap, item by item

| Item | Verdict | Detail |
|---|---|---|
| [README §34](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#34-the-ring-rule-a-step-that-leaves-the-zigzag-trap) ring rule (bare leg, 3-steps, depth 1 to 8) | **absent** | The wrapping geometry is their Lemma 2. A bare leg lengthened by a fixed ring at each depth is not there. Nearest: Theorem 3 of [01478](https://hexagonmath.org/2612.01478v1), an exact test for equal even paths. Its p. 6 has the bare path law (depths of the two ends add to ⌈n/2⌉−1), our §34(i) |
| [README §35](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#35-rings-with-bushes-long-spines-as-a-finite-check) spine theorem | **special case** | Bushes `()`, `(())`, `((()))`, `((()()))`. Lacking: `(()())`, `((())())`, `(((())))`, `(()()())` |
| Exact depth law | **has it** | Tip identity, [01789v4](https://hexagonmath.org/2612.01789v4) p. 4. Put d = z+1 and use Σ(2−deg) = 2: it becomes our Σ(2−deg)d = (n+2+D²)/2 |
| [README §32](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#32-the-zigzag-trap-no-tower-of-leaves-and-pairs) zigzag trap | **absent** | [01473](https://hexagonmath.org/2612.01473v1) has another obstruction, by degree sums, for one leaf at a time |
| [README §29](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#29-what-a-new-leaf-spoils-the-throat-and-the-path-law) gluing | **has it, stronger form** | Lemma 2 glues at any port, and [01156](https://hexagonmath.org/2611.01156v1) §6 at any node v and any e with g(v) = f(e) |
| [README §29](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#29-what-a-new-leaf-spoils-the-throat-and-the-path-law) clone lemma | **absent** | Pairs x, p−x in [01141](https://hexagonmath.org/2611.01141v1) are a relative for leaves only |
| [README §30](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#30-edges-as-nodes-the-loops-of-a-graceful-line-and-why-they-cannot-stay-short) loops of the permutation | **absent** | The maps in [01472](https://hexagonmath.org/2612.01472v1) and [02571](https://hexagonmath.org/2612.02571v1) are different ones |
| [README §33](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#33-two-brackets-at-a-time-the-jump-graph-is-connected-in-steps-of-two) two-bracket step | **stronger form, in what moves** | [01471](https://hexagonmath.org/2612.01471v1): one of the two is always the length 1 bracket, and long brackets can be frozen. Ours keeps v on slot 0 and gives an explicit route to the star in N−deg(v) steps; theirs does not |
| F-family, PD | **absent** | Relatives: [01470](https://hexagonmath.org/2612.01470v1) pins an edge to both ends; [01472](https://hexagonmath.org/2612.01472v1) contains Van Bussel's 6-node exception |

[`facts.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_younso/facts.py) checks the shared statements. Tip identity and our depth law: 211 throat lines, all trees on n ≤ 8, none wrong. Suffix criterion: 8,463 cases, n ≤ 8, none wrong. Gluing at a marked node: 170,221 random joins, none wrong. The path law holds for all throat lines of paths on n ≤ 13 nodes ([`cattell.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_younso/cattell.py)).

## 4. What they have that we lack, and what they leave open

**Branching.**
* **The marked-node bridge** ([01156](https://hexagonmath.org/2611.01156v1) §6). A ring can be hung on any node, not only the exit.
* **Why that is not yet branching.** Each ring adds at least min(k, h) to the depth of every other kept node, k and h being its two class sizes. After four joins no old node is within ports 0 to 3. Their words: "A branching recurrence must explain which other marked vertices will still be usable, or provide a relabeling that recovers them."
* **Many arms at one centre** ([01478](https://hexagonmath.org/2612.01478v1), Theorem 2). Any number of arms, but long, of nearly equal length, and ending in small trees.
* **A hub between big branches:** nothing with a bounded state. [01789v4](https://hexagonmath.org/2612.01789v4), if right, covers it for large n without a size.

**Unbounded degree.** The leaf thresholds of [01141](https://hexagonmath.org/2611.01141v1) and [01813](https://hexagonmath.org/2612.01813v1). We have nothing like them.

**General induction.**
* **Halving** ([01814](https://hexagonmath.org/2612.01814v1) §5). For each tree T, find one smaller tree J on ⌈n/2⌉ nodes such that *every* graceful line of J lifts to one of T. They report this for all 32,506 trees on 3 to 16 nodes. For all n it would prove the conjecture. Open.
* **A component rule** ([01471](https://hexagonmath.org/2612.01471v1) §4). Moves that keep the lengths used on each side reach every shape from the path, up to 10 nodes. Open beyond.
* **Bounded repair** ([01856](https://hexagonmath.org/2612.01856v1)). A new node at any old parent costs at most 9 old brackets, but the old tree changes shape.

**Stated as open:** degree 4 lobsters (15 letters, not done); rows of length 3, 4 or 5; a branching recurrence; halving for all n; an explicit n₀.

## 5. What is still not found of the spine theorem's family

**This read removes nothing beyond the degree 3 lobsters**, which [bush_B §7](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/bush_B.md) had already removed. Theorems 1, 4 and 5 of [01478](https://hexagonmath.org/2612.01478v1) and the claim in [01789v4](https://hexagonmath.org/2612.01789v4) leave out finitely many trees without naming a size, so they settle no given tree.

Counts from [`known.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_bush_B/known.py), leaving out checks of small trees by computer:

| Nodes | 11 | 12 | 13 | 14 |
|---|---|---|---|---|
| in no older class | 0 | 17 | 78 | 440 |
| nor a degree 3 lobster, nor in the "perhaps" classes of bush_B | 0 | 2 | 46 | 255 |

What remains, as types:
* spines with a `(((())))` bush, which reach three steps from the spine;
* lobsters with a degree 4 node, from `(()())`, `((())())` or `(()()())` bushes;
* mixtures of these.

**The smallest have 12 nodes, and there are two:**
* `() () (()) (((()))) () (()) ()`, three steps from the spine;
* `() () () ((()())) (()()) () ()`, a degree 4 lobster.

If the unverified degree 4 claim is right, only the first is left at 12 nodes. "Not found" means as a member of a published class. As single trees, both are graceful by published computer checks (all trees to 35 nodes). The smallest member found that no class and no such check covers has **36 nodes**; bush_B §7 prints one.

## 6. Three suggestions

1. **Credit, then harden §35.** Cite the tip identity in [README §35](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#35-rings-with-bushes-long-spines-as-a-finite-check) and 01471 in [README §33](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md#33-two-brackets-at-a-time-the-jump-graph-is-connected-in-steps-of-two). Keep the degree 4 claim under its own source. Then print our table in full in the repository: a table a stranger can check is what I could not get for theirs.
2. **Try two open arms, with depth as the budget.** Keep a pair of depths (exit, second node) as the state and use the marked-node bridge. The sinking bound says rings only push the second node down, so allow one move that lifts it: a relabeling of the core, or a ring laid at the second node. First test: a hub with two long bare legs and one bushy arm. If no finite set of pairs closes, record the pair that escapes. The depth law fixes the weighted total of all depths, so it can discard some pairs before any search.
3. **Put halving into the tournament.** "Every tree T has a smaller J all of whose graceful lines lift to T" is one sentence and covers all trees. Throw it first at trees with a hub between big branches, at 17 to 20 nodes, then ask for the version with v on slot 0. It dies at the first T where every J has a line that does not lift.

## Commands

```sh
cd tools/meet/referee/work_younso
g++ -O3 -march=native -fopenmp -o rows rows.cpp
./rows 3                # complete, lengths 1 to 3; under 1 s
./rows 4 40000000       # about 30 s; length 4 rejection is definite
./rows 5 1500000        # about 45 s; length 5 undecided
python3 -I facts.py     # 2 s
python3 -I cattell.py 13
cd ../work_bush_B && python3 known.py 12
```
