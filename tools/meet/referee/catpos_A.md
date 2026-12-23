# Referee A: every place of every node in evenly leafed caterpillars

**Verdict: NO GAP FOUND** in sections 3 and 4 of [`src/catpos/WRITEUP.md`](../../../src/catpos/WRITEUP.md), and a second program agrees on the whole base, including side difference 2 (21 to 53 nodes), which until now rested on one program.
So in an evenly leafed caterpillar with 16 or more nodes every node takes every place of its side, and any two such caterpillars joined by any edge have an α-labelling. The step is by hand, the base is by computer. This is one referee; reader B is still to come. The Graceful Tree Conjecture stays open.

| item | verdict |
|---|---|
| Lemma "one cut", both forms, with t < R_x | no gap |
| Lemma "a cut exists", with the bound on piece sizes | no gap |
| Class in the statement = class in the proof | yes, after one clarification (§3) |
| Base, difference 1 (17 to 42) and 2 (21 to 53); all nodes full from 16 | confirmed by my program |
| Section 4: two caterpillars, Theorem J, Corollary V | hypotheses met |
| Section 4 table "How far joining reaches"; sections 5 and 6 | not checked (outside the brief) |

Own code: [`work_catpos_A/`](work_catpos_A/). It was written and run on the base before I opened any program of the writer. I had read the write-up, so I knew its method (exact lists, joins, search); the code is independent, the joining idea is shared.

## 1. The one-cut lemma

Notation of the write-up. x has n_x nodes and is outside, y inside.

* **Joining.** Sums inside x are 0 … n_x − 2, those inside y go up by n_x. The cut edge needs p + (Q_x + d) = n_x − 1, so p = P_x − 1 − d. This is what is used. It needs 0 ≤ d ≤ P_x − 1.
* **That d is available.** v has index at least 1 in y (i(v) > c), so the left end of y carries a demand. "Not on the last j" gives d ≤ Q_y − j − 1 ≤ P_x − 1, by Q_y − P_x ≤ j. No control over which d comes back is needed, because x is asked with its last node as v, and J gives that node every place.
* **The demands asked of x.** Its v is its last node, so there is no demand at the right end. Its left end carries one because c ≥ 2. If w has a left demand it is passed on or automatic, as written; "automatic" uses that y has j nodes on that side.
* **The demand at the right end of w.** It exists exactly when it exists for y. Passed on or automatic; "automatic" uses that x has j nodes on that side.
* **The weak point t < R_x.** t′ = |R| − 1 − t ≥ |R| − R_x = R_y ≥ R_x, so the first case applies to t′ with the *same* cut. Turning inside out swaps "not on the first j" and "not on the last j" at both ends, and J allows every choice of demands. Nothing further is asked of the pieces. Sound.
* **The backward form.** Reversing the word sends (c, i, P, Q) to (L − c, L − 1 − i, Q, P). The hypotheses become c ≥ i(v) + 2, c ≤ L − 2, R_x ≥ R_y, P_x − Q_y ≤ j. As stated. J is unchanged by reversal.

v may be a leaf: a cut never separates a leaf from its spine node, and the argument uses only its index and side.

## 2. A cut exists

* A letter 1 puts exactly one node on each side and a letter 0 puts one node on one side, so D grows by 0 or 2, and −1 ≤ D(c₀) ≤ 0, 1 ≤ D(c₀ + 1) ≤ 2. D(c₀ − 1) ≥ −3.
* Q_y − P_x ≤ |D| + β in both cases (P = R, P ≠ R), and the mirror statement. The worst case is |D| = 3, which gives β + 3 = j exactly. So j is just large enough, and the sampled tests do reach it for β = 1 and 2.
* Sizes: a piece has at least 2·min(R_x, R_y) − β ≥ |R| − 3 − β ≥ n/2 − 3 − 3β/2 nodes. This is ≥ n₀ exactly when n ≥ 2n₀ + 6 + 3β. Sides of a piece: at least (n₀ − β)/2 ≥ β + 3 exactly when n₀ ≥ 3β + 6. Both correct; n₀ = 17 and 21 satisfy the second.
* Ranges: 2·17 + 5 + 3 = 42 and 2·21 + 5 + 6 = 53. Correct. Both pieces are smaller than w and in the class, so the induction is well founded.

No demand is ever put on a piece below n₀, so there is no caterpillar in the class for which the step asks a half for something the base lacks.

Test of the wording ([`cutlemma.py`](work_catpos_A/cutlemma.py), [output](work_catpos_A/out_cutlemma.txt)): random words for β = 1 to 4, from the smallest allowed size on, every node and both sides; 0 failures. The least slack in the piece size seen is 1 node.

## 3. The class

The three conditions pass to every stretch, and a shift by one step only changes the sign of the surplus. The definitions in the write-up and the glossary agree, and my separate count of the words ([`count.py`](work_catpos_A/count.py)) and the writer's agree at every size from 8 to 53.

**One clarification for the clean proof.** The conditions are on a *word*, and one tree has up to four words, since the spine may end at a leaf or one step before. 1001… and 00001… are the same tree; the first can be in the class, the second is not. The theorem should say "a caterpillar with *some* spine word in W(2)". It is proved for that reading. The glossary entry has the same looseness.

## 4. My program

[`base.cpp`](work_catpos_A/base.cpp) keeps, for each word and each node v, all triples (place of the first spine node, place of v, place of the last). To 15 nodes: complete enumeration. After that: joins at every spine edge with either piece outside; what is left is searched, and every labelling found is checked on its real labels from the definition.

| | β = 1, j = 4 | β = 2, j = 5 |
|---|---|---|
| every node full | — | 16 to 33 nodes: all |
| J, every node, place and choice of demands | 17 to 33: all 100% | 21 to 33: all 100% |
| 34 up to 42 / 53, one word of each mirror pair | every pair has a usable cut or is met by joins | same; 0 open |

* Logs: [β = 1](work_catpos_A/out_beta1.txt), [β = 2](work_catpos_A/out_beta2.txt). "Usable cut" here allows pieces under 21 nodes when J was computed for them, so fewer pairs need joins than in the writer's log (none from 41 on; the writer has some to 46).
* **Agreement with the writer's log.** Pairs without J at 12, 13, 14, 15, 17, 18, 19 nodes: 560, 782, 1058, 1279, 469, 147, 20 in both. Impossible demands at 20 nodes: 6 with one word of each mirror pair, against 12 in the write-up. They are why β = 2 starts at 21.
* **Joins against lists.** To 15 nodes no join gave a triple outside the complete list.
* **Rebuilt in full.** 260,000 random (word, node, place, demands) at 21 to 33 nodes were turned into explicit labellings and checked: 0 wrong.
* **The proof run literally** ([output](work_catpos_A/out_literal.txt)): 20,000 random requests at each size 54 to 60, cut as the lemma says, with exactly the demands of the proof. 139,793 of 140,000 were built, 0 wrong. The other 207 stopped at a piece of 34 nodes, which belongs to the base (34 to 53) and which this builder does not carry; they are not failures of the step.

A mistake of mine, corrected: a first version did not add the mirrored labelling for words equal to their own mirror image, and so reported J missing for 18 pairs at 21 and at 22 nodes. It was bookkeeping, not a counterexample.

What the two programs share: the joining rule. That rule is Classical and is machine-checked in the repository.

## 5. Section 4

* **Two caterpillars.** Kotzig 1973, Lemma 5 (README §39) asks one thing: α-labellings of X and C in which b and c have a common depth. Full gives depth 0 for both. Nothing is needed on sizes, sides or the number of edges at b and c. In fact fullness is far more than needed here: one end place for each of b and c is enough.
  Test: 20,000 random pairs of class caterpillars, 16 to 33 nodes each, random edge: all built, 0 wrong.
* **With Theorem J.** The condition near(C) ≤ far(X) ≤ far(C) is the one in the [note](../../../notes/note_root_positions/note.md), §2, for two full trees. Correct.
* **With Corollary V.** t_i ∈ D(c_i) holds because C_i is full and has more than t_i nodes on its root's side. Correct. The labelling obtained is even an α-labelling, more than the "graceful" that is claimed.

## 6. Wording to change

1. "Some spine word" in the statement and the glossary (§3).
2. "Kotzig 1973 is unread here" (Status, §7) is out of date: README §39 records it as read, with no depth sets of caterpillars in it.
3. "β = 2 has no second program" (§3 table, §7) can go.

## 7. The lead: pieces that interleave

The rule behind it is short. Let X have distinct places with edge sums 0 … m − 2 (m nodes), where the places on its two sides may have holes; let Y fill exactly the other places with sums m … n − 2; let the joining edge have sum m − 1. Then the union is an α-labelling. Moving one side of Y by s and the other by −s changes no sum, so Y can be prepared separately.
With no holes this is Kotzig's rule. The hard part is which hole patterns a piece can have, and that is not answered by the rule.

Two short web searches found no statement of it under a name, and none on every place of every node of a caterpillar (nearest: Cattell 2007 for paths; shifted labellings with one solid gap, as in Barrientos and Minion). Two searches settle nothing: **whether it is known is open**, and I make no claim of novelty.

## 8. Commands

```sh
cd tools/meet/referee/work_catpos_A; g++ -O3 -march=native -std=c++17 -fopenmp -o /tmp/base base.cpp
/tmp/base 2 5 15 33 53 21 20000     # beta j, exact to, table to, last size, n0, rebuilds per size; about 3 minutes, 4 cores
/tmp/base 1 4 15 33 42 17 20000     # seconds
LARGE=20000 /tmp/base 2 5 15 33 33 21 200    # the proof run literally, and two joined caterpillars; about 2 minutes
python3 cutlemma.py 1 20; python3 cutlemma.py 2; python3 cutlemma.py 3; python3 cutlemma.py 4
```
