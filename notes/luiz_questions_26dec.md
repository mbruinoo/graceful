# README §43.3 against Questions 7.2 and 7.3 of Luiz's thesis (26 December 2026)

**Helm note (26 Dec).** Referee: [stands with repairs](../tools/meet/referee/luiz_questions_A.md) (wording). Read with these: legs are "apart from single nodes"; the reason the tree before subdivision must be a caterpillar is in the report, section 2; both answers were known by computer for 15 to 36 nodes (Brinkmann et al. 2012, thesis p. 91), so §43.3 adds all sizes; Luiz, Campos and Richter 2019 is unread, so a later answer in print is not excluded.

**Result.** Read with the thesis's own definitions, the theorem of README §43.3 answers **both** questions with **yes**.
This is a short deduction from that theorem (itself **Proved**, computer-assisted), written by one session and **not yet
refereed**. A referee should check §2 (the translation) against pp. 91–93 and 161 of the thesis.

![one lobster for each question, with an α-labelling](../figures/luiz_questions.png)

## 1. The thesis's definitions, in our words

Source: A. G. Luiz, doctoral thesis, Unicamp 2018, Chapter 1 (spine), §4 opening (pp. 91–93, Figures 4.4 and 4.5) and
p. 161. Read in the verified transcription in the author's Drive, made by AI readers.

* **Spine:** a longest path (v1, …, vt) of the tree.
* **Legs:** what is left, piece by piece, when the spine's edges are removed. With at most 3 edges per node a leg at an
  inner spine node is one of three: a **1-leg** (one leaf), a **2-leg** (a path of 2 nodes), a **Y-leg** (a node with
  two leaves).
* **Forbidden ending:** the start of the spine together with its legs, looking like one of three: v2 bare and a 2-leg at
  v3; a 1-leg at v2 and a 2-leg at v3; 1-legs at v2 and v3 and a 2-leg at v4. The other three of the "six forbidden
  endings" are the same three at the far end.
* **Family ℱ** (p. 91): take any tree with 4k nodes all of odd degree and put one new node in the middle of every edge.
* **Question 7.2:** a lobster with at least 15 nodes, largest degree 3, no Y-leg, two forbidden endings, not in ℱ: does
  it have an α-labelling?
* **Question 7.3:** does every lobster with at least 15 nodes, largest degree 3, **with** Y-legs have an α-labelling?

## 2. Translation to the four letters

| Handle | Plain meaning (our words) | Example |
|---|---|---|
| **word** | one letter for each inner spine node v2 … v(t−1); v1 and vt are leaves | `0P0` is a path of 5 nodes with a path of 2 nodes hung at its middle node |
| `0` | bare spine node | |
| `L` | spine node with a leaf (1-leg) | |
| `P` | spine node with a path of 2 nodes (2-leg) | |
| `C` | spine node with a node that has two leaves (Y-leg) | |
| **forbidden start** | the word begins `0P`, `LP` or `LLP` | `LP…` |
| **forbidden finish** | the word ends `P0`, `PL` or `PLL` | `…PLL` |

A check of the translation against the thesis's Figure 4.5: (a) reads `0P0L0PPLL`, begins `0P` and ends `PLL` (the
thesis: two forbidden endings); (c) reads `0P0P0P0LL`, one; (d) reads `00PP0P0LL`, none. All three agree.

**ℱ among lobsters with at most 3 edges per node is `(0P)^k 0` with k odd.** The tree before the new nodes are added has
all degrees 1 or 3. The result is a lobster only if that tree is a caterpillar; with 4j nodes it has 2j − 1 spine nodes
of degree 3, each with a leaf. Putting a node in the middle of every edge gives the word `0P0P…P0` with 2j − 1 letters
`P`, on 8j − 1 nodes. So ℱ's lobsters are exactly the family excluded by §43.3.

## 3. The two answers

§43.3: every lobster with at least 3 nodes and at most 3 edges per node has an α-labelling except five trees of 8 to 12
nodes and `(0P)^k 0`, k odd.

* **7.2: yes.** At 15 nodes or more the only exceptions are in ℱ, which the question leaves out. So every lobster it asks
  about has an α-labelling.
  Example: `0P0P0PLL`, 18 nodes, forbidden at both ends (`0P`, `PLL`); upper picture.
* **7.3: yes.** No member of ℱ has a Y-leg (its words use only `0` and `P`, whichever longest path is the spine), and
  the five other exceptions have at most 12 nodes.
  Example: `0P0C0P0`, 16 nodes; lower picture.

The theorem covers every such lobster whatever longest path is called the spine, so the answers do not depend on that
choice (the choice can change which legs are Y-legs or which endings are forbidden).

Theorem 4.4 of the thesis (no Y-leg, at most one forbidden ending) and these two questions between them cover every
lobster with largest degree 3 on 15 or more nodes outside ℱ. The answer to the thesis's Question 4.3 for lobsters is the Corollary already in §43.3.

The two pictured labellings are found and checked by `python3 src/figs/luiz_questions.py`.
