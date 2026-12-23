# Every node of an evenly leafed caterpillar takes every place

**Theorem A.** *Let T be a caterpillar with n ≥ 16 nodes that has some spine word in W(2) (defined below). Then for every node v of T and every place t of the side of v there is an α-labelling of T with v on place t.*

**Theorem B.** *Take two such caterpillars and join any node of one to any node of the other by an edge. The resulting tree has an α-labelling.*

Trees as in Theorem B are in general not caterpillars. The step to all sizes is by hand (§§2 to 4); it starts from a finite list of cases, up to 53 nodes, done by computer (§5).
**Status: Theorems A and B Proved, with a computer-checked base.** Referee A found no gap, and B's own check of this file passes (§8).

This is Reader B's file: the proof written again from the start, with its own check ([`check_catpos/`](check_catpos/)). First written in [`src/catpos`](../../src/catpos/WRITEUP.md); referee A: [`catpos_A.md`](../../tools/meet/referee/catpos_A.md).

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| caterpillar, spine | a tree with a path (the spine) such that every other node is a leaf hanging on it | a path with some leaves |
| word | the spine from one end to the other, one letter per spine node: 0 = bare, 1 = carries one leaf. L letters, n = L + (number of 1s) nodes | 0 1 0: path a – b – c with a leaf on b, 4 nodes |
| several words for one tree | the spine may stop at an end leaf or one node before it, and may be read from either end. So a tree has several words | 0 0 0 0, 1 0 0, 0 0 1 and 1 1 are all the path on 4 nodes |
| step, index i(v) | spine nodes stand at steps 0, 1, …, L − 1. i(v) is the step of v, or of the spine node that the leaf v hangs on | leaf on b: index 1 |
| side | the two colour classes of the tree; every edge joins the two sides | 0 1 0: {b} and {a, c, leaf} |
| place | on a side with m nodes, the places are 0, …, m − 1, counted from the outer end of the line | — |
| α-labelling | places on both sides, all different on each side, so that the *sums* (place + place, one per edge) are 0, 1, …, n − 2, once each | b on 0; a, c, leaf on 0, 1, 2: sums 0, 1, 2 |
| depth | m − 1 − place: how many places of its side lie between the node and the gap | the highest place has depth 0 |
| turning inside out | replace every place by the depth | b on 0; a, c, leaf on 2, 1, 0 |
| surplus | in a stretch of consecutive letters: bare nodes at even steps minus bare nodes at odd steps. Without its sign it does not depend on where the counting of steps starts | 0 1 0 has surplus 2; 0 0 has 0 |
| W(β) | the words with no 000, no 1111, and surplus between −β and β in every stretch. "Evenly leafed" means: some word in W(2) | 0 1 0 is in W(2), not in W(1) |
| full | the node takes every place of its side, each in some α-labelling | — |
| demand | a wish about one end of the spine: "not on the first j places" or "not on the last j places" of its side | j = 5 below |
| J(w, v) | v takes every place, *and* any choice of demands at the ends can be met at the same time (§3) | — |

The usual form of an α-labelling: put one side on the labels 0, 1, … by place and the other on n − 1, n − 2, … by place. An edge with sum s then has length n − 1 − s, so the lengths are 1, …, n − 1, and all arcs pass above the gap between the two sides.

**The class is a condition on a word, not on a tree.** 1 0 0 1 … and 0 0 0 0 1 … can be the same tree, and only the first can lie in W(2). One good word is enough.

## 1. Two facts used all the time

**Inside out** (Classical). *Turning an α-labelling inside out gives an α-labelling.* If the sides have a and b nodes, a sum s becomes (a − 1) + (b − 1) − s = n − 2 − s. ∎

**Lemma 1, the joining rule** (Classical: Kotzig 1973, Lemma 5, p. 273). *Let X and Y be trees with α-labellings, b a node of X and c a node of Y. Join b and c by an edge; the side of X without b and the side of Y with c become one side, and the other two sides become the other. Put X outside and Y inside: places of X stay, and a place of Y grows by the number of nodes of X on that side. If the place of c in Y equals the depth of b in X, the result is an α-labelling.*

*Proof.* Let b lie on a side of P nodes of X, the other side of X having Q nodes, so X has P + Q nodes. On each side the places are filled without holes or repeats. The sums in X are 0, …, P + Q − 2. A sum in Y grows by P + Q, so these are P + Q, …, n − 2. With d the place of c in Y, b stands on P − 1 − d and c on Q + d: their sum is P + Q − 1, the one missing. ∎

In what follows w = x|y means: cut the word after c letters, x the first c letters, y the rest. The two pieces are caterpillars, and cutting removes exactly one edge, between the last spine node of x and the first spine node of y. A leaf stays with its spine node. Every stretch of a word in W(β) is in W(β), so x and y are in W(β).

**Notation for a cut.** R is the side of v in w. P is the side of the last spine node of x, Q the other side; the first spine node of y lies in Q. R_x, R_y, P_x, Q_y, … are the numbers of nodes of x, y on that side of w.

## 2. The statement that is carried along

Fix j ≥ 1. **J(w, v)** says:

> For every place t of the side of v, and for every choice of one demand at each end that carries one, there is an α-labelling of w with v on t that meets the chosen demands.
>
> * The left end carries a demand if i(v) ≥ 1. It is about the first spine node: either "not on places 0, …, j − 1" or "not on the last j places" of its side.
> * The right end carries a demand if i(v) ≤ L − 2. It is about the last spine node, with the same two choices.

J(w, v) implies that v is full. Reading the word backwards exchanges the two ends and changes nothing else, so J(w, v) holds exactly if it holds for the reversed word.

## 3. One cut

**Lemma 2.** *Let w = x|y be cut after c letters, and let both sides of x and both sides of y have at least j nodes.*

* *(v in y)* *Suppose 2 ≤ c < i(v), R_x ≤ R_y and Q_y − P_x ≤ j. If J holds for (y, v) and for (x, last spine node of x), then J(w, v) holds.*
* *(v in x)* *Suppose i(v) + 2 ≤ c ≤ L − 2, R_x ≥ R_y and P_x − Q_y ≤ j. If J holds for (x, v) and for (y, first spine node of y), then J(w, v) holds.*

*Proof.* The second form is the first one for the reversed word: reversing turns c, i(v), x, y, P, Q into L − c, L − 1 − i(v), y, x, Q, P. So let v be in y, and let t and the demands be given. Since i(v) > 2, w has a demand at its left end. It has one at its right end exactly if i(v) ≤ L − 2, that is, exactly if y has one there.

*Case t ≥ R_x.*

1. *Label y.* In y the index of v is i(v) − c ≥ 1, so the left end of y carries a demand. By J(y, v) there is an α-labelling of y with
   * v on place t − R_x (this is one of the places 0, …, R_y − 1);
   * the first spine node of y not on the last j places of its side;
   * if the right end carries a demand: the last spine node "not on the last j places" if w asks that; if w asks "not on the first j", either choice.
2. *The place d of the first spine node of y.* It satisfies d ≤ Q_y − j − 1 ≤ P_x − 1. So P_x − 1 − d is a place of side P in x. We have no say in which d comes out, and need none.
3. *Label x.* Its node "v" is now the last spine node, so the right end carries no demand; as c ≥ 2, the left end does. By J there is an α-labelling of x with the last spine node on place P_x − 1 − d, that is, at depth d, and the first spine node not on the first j places if w asks that; if w asks "not on the last j", either choice.
4. *Join*, x outside and y inside (Lemma 1). v moves to t − R_x + R_x = t.
5. *Demands of w, left end.* The first spine node of w is in x and keeps its place. "Not on the first j" was arranged in step 3. "Not on the last j" holds by itself: its place is below the number of nodes of x on its side, and at least j more nodes of that side are in y.
6. *Demands of w, right end.* The last spine node is in y. "Not on the last j" was arranged in step 1, since the places of y are the last ones of each side in w. "Not on the first j" holds by itself: at least j nodes of its side are in x, further out.

*Case t < R_x.* Let t′ = |R| − 1 − t. Then t′ ≥ |R| − R_x = R_y ≥ R_x. Exchange "first" and "last" in every demand of w. By the first case, with the same cut, there is an α-labelling with v on t′ that meets the exchanged demands. Turn it inside out: v goes to t, and "not on the first j places" becomes "not on the last j places" and conversely. ∎

## 4. There is always a cut

**Lemma 3.** *Let β ≥ 0, j = β + 3 and n₀ ≥ 3β + 6. Let w be a word with n ≥ 2n₀ + 6 + 3β nodes and surplus between −β and β in every stretch. For every node v there is a cut that meets the conditions of Lemma 2 on c, on sizes and on sides, in one of its two forms, and both pieces have at least n₀ nodes.*

(Only the surplus is used here, not the conditions on 000 and 1111.)

*Proof.*

1. *Sides of a stretch.* A letter 1 puts one node on each side, a letter 0 puts one node on one side. So the two sides of any stretch differ by exactly its surplus without sign, hence by at most β.
2. *The balance point.* For a cut after c letters let D(c) = R_x − R_y. When c grows by one letter, 0 or 1 nodes of R change from y to x, so D grows by 0 or 2. It goes from −|R| to |R|. Let c₀ be the last c with D(c) ≤ 0. Then −1 ≤ D(c₀) ≤ 0 and 1 ≤ D(c₀ + 1) ≤ 2 and −3 ≤ D(c₀ − 1) ≤ 0.
3. *The cut.*
   * i(v) > c₀: cut at c = c₀, first form, |D| ≤ 1.
   * i(v) = c₀: cut at c = c₀ − 1, first form, |D| ≤ 3.
   * i(v) < c₀: cut at c = c₀ + 1 ≥ i(v) + 2, second form, |D| ≤ 2.
4. *The condition on the cut edge.* In the first form D ≤ 0, so R_y = R_x + |D|. If R = P, then Q_y ≤ R_y + β = P_x + |D| + β. If R = Q, then Q_y = R_y = R_x + |D| ≤ P_x + β + |D|. Both times Q_y − P_x ≤ |D| + β ≤ β + 3 = j. In the second form, in the same way, P_x − Q_y ≤ |D| + β ≤ β + 2.
5. *Sizes of the pieces.* By 1, |R| ≥ (n − β)/2. The smaller of R_x, R_y is (|R| − |D|)/2 ≥ (|R| − 3)/2, and the other side of the same piece has at most β fewer nodes. So a piece has at least |R| − 3 − β ≥ n/2 − 3 − 3β/2 ≥ n₀ nodes.
6. *Sides of the pieces.* By 1 again, each side of a piece has at least (n₀ − β)/2 ≥ β + 3 = j nodes.
7. *Distance from the ends.* A letter stands for at most 2 nodes and n₀ ≥ 6, so each piece has at least 3 letters: 2 ≤ c ≤ L − 2. ∎

**Proposition 4** (the step). *Let β, j = β + 3 and n₀ ≥ 3β + 6 be given. If J(w, v) holds for all w in W(β) with n₀ ≤ n ≤ 2n₀ + 5 + 3β nodes and all v, then it holds for all w in W(β) with n ≥ n₀ nodes and all v.*

*Proof.* Induction on n. For n ≥ 2n₀ + 6 + 3β take the cut of Lemma 3. Both pieces are in W(β), have fewer than n and at least n₀ nodes, so J holds for them and any of their nodes. Lemma 2 gives J(w, v). ∎

## 5. The first sizes, by computer

**Proposition 5** (by computer).

* *(a) J with j = 5 holds for all w in W(2) with 21 to 53 nodes and all v.*
* *(b) In every word of W(2) with 16 to 20 nodes every node is full.*
* *(c) J with j = 4 holds for all w in W(1) with 17 to 42 nodes and all v.*

*What is computed.* For a word w and a node v the program keeps a table of triples (place of the first spine node, place of v, place of the last spine node). A triple enters only if an α-labelling with these places exists, for one of four reasons:

1. it is in the complete list of α-labellings of w (to 15 nodes);
2. Lemma 1, applied to a cut of w and to triples of the two pieces;
3. it is a triple already found, turned inside out or read backwards;
4. a search found a labelling (16 to 31 nodes), which was then checked from the definition.

So the tables may miss triples but contain no false one, and J only asks for *existence*. J(w, v) is then read off the tables, demand by demand.

* **16 to 33 nodes.** Joining gives almost everything; each demand it leaves open goes to the search. For W(2) all are found from 21 nodes on. At 20 nodes 6 demands (one word of each mirror pair) are impossible by complete search, which is why (a) starts at 21.
* **34 to 53 nodes.** For each word and node: either there is a cut as in Lemma 2 with both pieces of at least 21 nodes, and Lemma 2 applies; or J is read off the joins of pieces with at most 33 nodes. For W(2) no pair has such a cut below 42 nodes, so up to 41 nodes everything comes from joins, and from 47 on every pair has one.

| | (a) β = 2, j = 5, both pieces ≥ 21 | (c) β = 1, j = 4, both pieces ≥ 17 |
|---|---|---|
| nodes, by tables | 21 to 33: every pair (w, v) has J | 17 to 33: every pair has J |
| pairs not full at 16 to 20 nodes | 0 | — |
| last size at which the search was needed | 31 | 25 |
| larger sizes | 34 to 53: 0 pairs open | 34 to 42: 0 pairs open |
| pairs at the largest size (one word of each mirror pair) | 64,257,889 | 10,584 |
| undecided demands; wrong search results | 0; 0 | 0; 0 |

Commands in §10; outputs [`base_beta2.txt`](check_catpos/out/base_beta2.txt) (about 4 minutes on 4 cores) and [`base_beta1.txt`](check_catpos/out/base_beta1.txt) (17 seconds).

*Three programs agree on (a) and (b):* the first writer's ([`closure3.cpp`](../../src/catpos/closure3.cpp), [`request.cpp`](../../src/catpos/request.cpp)), referee A's ([`base.cpp`](../../tools/meet/referee/work_catpos_A/base.cpp)) and the one here ([`check.cpp`](check_catpos/check.cpp)). They were written separately but share the idea of joining (Lemma 1). The numbers of pairs without J at 12, 13, 14, 15, 17, 18, 19 nodes are 560, 782, 1058, 1279, 469, 147, 20 in all three.

## 6. The theorems

**Theorem 6.** *J with j = 5 holds for all words of W(2) with 21 or more nodes and all nodes. J with j = 4 holds for all words of W(1) with 17 or more nodes and all nodes.*

*Proof.* Proposition 4 with β = 2, n₀ = 21 (n₀ ≥ 12; first sizes 21 to 53) and Proposition 5(a); with β = 1, n₀ = 17 (n₀ ≥ 9; first sizes 17 to 42) and Proposition 5(c). ∎

**Proof of Theorem A.** Take a word of T in W(2). For n ≥ 21 use Theorem 6: J implies full. For 16 ≤ n ≤ 20 use Proposition 5(b). ∎

**Proof of Theorem B.** Let b in X and c in Y be the two nodes. By Theorem A there is an α-labelling of X with b on the highest place of its side, at depth 0, and one of Y with c on place 0. Join them by Lemma 1. ∎

Theorem B uses very little of Theorem A: one end place for each of b and c.

**What is not claimed.** Nothing here covers caterpillars with long bare or long leafed stretches, or with several leaves on a spine node, and some of those have nodes that are not full ([`src/catpos`](../../src/catpos/WRITEUP.md) §2). The Graceful Tree Conjecture stays open.

*Credit.* α-labellings and their inside-out form: Classical (Rosa 1967). Joining rule: Kotzig 1973, Lemma 5, p. 273, who also gives the places of the end of a path (Theorem 4). Every place of every node for *paths*: Cattell 2007, Theorem 2 (corrected by two missing cases, README §39). Searches found no statement of Theorem A; that is the result of a search, not a proof that it is new.

## 7. What was changed against the first write-up

No statement had to be weakened, and no gap was found.

1. The theorem now says "**some** spine word in W(2)" (referee A's point). The proof was always about a word.
2. Lemma 3 is stated for the surplus condition alone; the conditions on 000 and 1111 are not used in it. They are used only in the first sizes. This is wider than before, with the same proof.
3. Lemma 2 states its second form in full, and asks for "at least j nodes on both sides of both pieces" there too.
4. Kotzig 1973 has been read and is cited for the joining rule. The first sizes for β = 2 rest on three programs, not one.

## 8. The check

Written from the statements in this file; expectations before the first run: [`expected.md`](check_catpos/expected.md). Program [`check.cpp`](check_catpos/check.cpp); a sample of its labellings is tested again by [`verify.py`](check_catpos/verify.py), which shares no code with it. Every labelling is tested on its real labels.

| tested | how | result |
|---|---|---|
| Lemma 1 | every two labelled caterpillars with at most 7 nodes, words with letters 0, 1, 2, every b and c | equal place and depth: 1,866,951 joins, all valid; otherwise 5,160,850, none valid |
| Lemma 2, against complete lists | every word with letters 0, 1, 2 to 14 nodes, every node and cut, j = 1 to 4 | 2,554 cuts meet all hypotheses (2,504 with j = 1, 50 with j = 2, none with j = 3, 4); conclusion never false |
| Lemma 2, larger j | words of W(1) at 16 to 28 nodes with j = 3; of W(2) at 16 to 23 with j = 3 and 16 to 24 with j = 4. Do joins alone, without search, give the conclusion? | 10,404, 4,684 and 100 cuts meet all hypotheses; never missed |
| Lemma 3 | β = 1: all 18,220 words with 27 and 28 nodes; β = 2: all 3,952,068 with 36; no condition on runs. And 8,000 random words to 335 nodes | 0 failures; the size bound is met with 1 node to spare at the tightest, and the difference j is reached |
| Proposition 5 | §5 | 0 open |
| Theorem A, 16 to 20 nodes | 20,000 random (word, node, place), labelling written out | all built, 0 wrong |
| J, 21 to 53 nodes | 40,000 random (word, node, place, demands), written out | all built, 0 wrong |
| Theorem 6, the proof carried out literally | cut as in Lemma 3, demands as in Lemma 2: 20,000 at 54 to 113 nodes, 5,000 at 200, 500 at 500 | all built, 0 wrong |
| Theorem B | 20,000 random pairs with 16 to 75 nodes each, random edge | all built, 0 wrong |
| second reading | 1,710 of the labellings for β = 2, by `verify.py` | 0 wrong |

Random words are drawn uniformly from the class of their size. β = 1 has the same tests with fewer samples, all passed. Outputs: [`out/`](check_catpos/out/).

*Mistakes of mine on the way, all in the program:* the builder chose a new cut after reading a word backwards and could go round for ever; the first two generators of random words got stuck. None of them touched a table.

## 9. A wider class?

**The step goes through as it stands; what is missing is the finite list.** For surplus 3, Lemmas 2 and 3 are already proved above, with j = 6. For up to two leaves per spine node, Lemma 2 holds word for word (it never uses how many leaves a letter carries, and the check above includes letter 2); in Lemma 3 one letter can move D by 4, so |D| ≤ 7 and j = β + 7, with larger pieces.
**Observation:** with surplus at most 3 (runs as before) every node is full at 16 to 27 nodes, all words; with letters 0, 1, 2, no 000, no four leafed spine nodes in a row and surplus at most 2, every node is full at 19 to 23 nodes, all words, while at 18 nodes 28 pairs (word, node) are not. Fullness is less than J: J with j = 6 or 9 was not established at any range of sizes, so neither class is proved.
I had expected two leaves on a spine node to fail at every size; it does not at these. Output: [`lead.txt`](check_catpos/out/lead.txt).

## 10. Commands

```sh
cd notes/proofs/check_catpos; g++ -O3 -march=native -std=c++17 -fopenmp -o /tmp/catposB check.cpp
/tmp/catposB lemma1 7; /tmp/catposB lemma2 14 2
/tmp/catposB lemma3 1 2; /tmp/catposB lemma3 2 1
/tmp/catposB lemma2t 1 3 17 28; /tmp/catposB lemma2t 2 3 21 23; /tmp/catposB lemma2t 2 4 21 24
DUMP=/tmp/d1.txt /tmp/catposB base 1 4 17 33; DUMP=/tmp/d2.txt /tmp/catposB base 2 5 21 33     # Proposition 5, then random labellings
python3 verify.py /tmp/d1.txt; python3 verify.py /tmp/d2.txt
CAP=20000000 /tmp/catposB tables 3 1 16 27; CAP=2000000 /tmp/catposB tables 2 1 19 23 0 0 2 14      # section 9; CAP limits a single search
```
