# Referee report cycle_A: the free step down is right, and every fixed bound on the cycles fails

On [`src/pdstep/WRITEUP.md`](../../../src/pdstep/WRITEUP.md). Own code, in [`work_cycle_A/`](work_cycle_A/). No other report on that file was read.

## Verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | §1 (a): π is a permutation of 1..n−1 | **NO GAP FOUND** |
| 2 | §1 (b): hang every node of one cycle (or any union of cycles) straight onto v; the line stays graceful, v stays on slot 0 | **NO GAP FOUND** |
| 3 | §1 (c) and the consequences drawn from it | **NO GAP FOUND** |
| 4 | Bounds 3 and 4 fail at 9 and 22 nodes; the counts for v next to the end of a path | agrees with my counts everywhere I repeated them (list in §3) |
| 5 | **C5** as a statement about every tree | **FALSE.** On the path with 148 nodes, wherever v is put, every graceful line with v on slot 0 has a cycle of length 6 or more. The same holds for every path on 329 or more nodes. |
| 6 | **The author's prediction: any bound of this kind grows without limit** | **TRUE**, argued for all sizes in §2: for every k there is a size from which no path has all cycles of length at most k. The same for brooms and for spiders with a fixed number of legs, so every largest degree gives counterexamples. |

Bound 6 fails as well, on the path with 513 nodes. 148 is the smallest size at which my method gives a NO for bound 5. It is not shown to be the smallest counterexample: between 26 and 147 nodes I have lines with bound 5 for some paths and no failure.
The arguments in §2 and §4 are mine and have not been refereed.

**What this does to the plan.** The step down is free and stays. "All cycles at most k" cannot be the induction property for any fixed k. What survives is a bound that grows with n (the data look like a multiple of log n), or a bound that depends on how few leaves the tree has.

---

## 1. Job 1: the free step down

**What is needed.** Exactly two things: the brackets form a tree with lengths 1..N once each (N = n − 1), and v sits on an end slot. "Largest degree" is *not* needed; it only makes the statement "v still has largest degree afterwards" true.
With v on an inner slot s the statement has no meaning as written, because a bracket from c straight to v has length |c − s|, never N, and two slots can be equally far from v.

**Reading, line by line.** Each slot c ≥ 1 owns one bracket, the one towards v, and each bracket has one owner; so π is a permutation. A cycle Z of π owns exactly the lengths in Z.
After re-hanging, c in Z has length c, so Z still owns exactly the lengths in Z. From any slot, the old way to v either meets no node of Z, or is cut short at the first one; so every slot still reaches v, and N brackets on N + 1 joined slots are a tree. No step uses more.

The consequences hold too. The bracket of length N joins slots 0 and N, so slot N is always a cycle by itself. If c gets a length d > c, then c − d is off the line, so c hangs on c + d, which gives the *room* rule.
A line that is not the star has a slot not hung on v; its cycle is a proper step down.

**Break test** ([`lemma.cpp`](work_cycle_A/lemma.cpp); each result re-tested from the definition: lengths, reach, degrees, distances, brackets outside Z unmoved).

| lines | cycles undone one at a time | unions of cycles undone | bad |
|---|---|---|---|
| **every** graceful line on 5 to 12 nodes (1,112,032 at 12) | 6,299,084 | 779,354 (all unions, to 10 nodes) | 0 |
| random lines: 300 on 30 nodes, 100 on 80, 20 on 200, 4 on 400 | 3,197 | | 0 |

## 2. Why every fixed bound fails

### The picture: near the two ends, long brackets are balanced

```
 slot  0 1 2 . . x . . . . . . . . . . . . . . . N-y . . N
                 \______________________________/            length N - j,   j = x + y
 x = distance of the left foot from the left end,  y = distance of the right foot from the right end
```

The bracket of length N − j has x + y = j. Put weight 1/i on the slot at distance i from its end. The two feet weigh 1/x + 1/y, and this is **at least 4/j, with equality only for x = y = j/2.**

* The long brackets j = 1..J together need weight at least 4(1 + 1/2 + … + 1/J).
* On a path each slot has at most two brackets, so the slots at distance 1..J from the two ends offer at most 2 · 2 · (1 + 1/2 + … + 1/J).

**Demand and supply are the same number.** So, up to a fixed amount, nothing is wasted: nearly every slot near an end has *both* its brackets long, and nearly every long bracket has x ≈ y.
Now follow π. A right slot N − i owns a long bracket with j = i + x > i, so its length N − j is again a slot near the right end, further in, at about 2i. Then 4i, then 8i, always further in. A cycle has to come back, and it cannot come back in few steps.

### The statement

Let T have n = N + 1 nodes, v on slot 0, d = deg v, d_N the degree of the node on slot N, and let m be the sum of (deg w − 2) over the nodes w ≠ v of degree above 2. Write H(q) = 1 + 1/2 + … + 1/q, J = ⌊(N − 1)/2⌋ and

C = 3H(d − 1) + 3H(d_N − 1) + m.

**If H(J) > (5/9) · 4^k · C, then every graceful line of T with v on slot 0 has a cycle of length more than k.**

For a path C ≤ 6 for every n. So **for every k, all long enough paths fail bound k**, and the least possible longest cycle is at least a fixed multiple of log log n. For a spider with v at its centre m = 0 and C ≤ 3H(d − 1) + 3; for a broom likewise. So every largest degree d has trees that fail bound k.

### The steps

1. *Supply and demand.* Since J < N/2, the left slots 1..J and right slots N−J..N−1 are different. If x = 0 (at most d − 1 of the brackets j ≥ 1) or y = 0 (at most d_N − 1), the feet weigh only 1/j, which is 3/j short. The slack a degree above 2 gives is at most m.
   Let e_j = 1/x + 1/y − 4/j when x, y ≥ 1, and let *missing* be the sum of 1/i over all missing long brackets, counted up to max(2, degree) at each of these slots. Then **missing + Σ e_j ≤ C.**
2. *Bad right slots.* Call i in 1..J bad if N − i has a bracket that is not long (one missing at least), or hangs on v. The bad ones weigh at most C + H(d − 1) ≤ (4/3)C.
3. *One step.* If i is not bad, N − i hangs on a slot x ≥ 1 by a long bracket. Put F(i) = i + x ≤ J. Then π(N − i) = N − F(i) and F(i) > i. F takes no value twice, because the lengths differ.
4. *Going back.* For any set S, the i with F(i) in S weigh at most Σ (e_j + 4/j) over j in S, so at most C + 4 · (weight of S).
5. So the i that turn bad within k − 1 steps weigh at most (5/3) · C · (1 + 4 + … + 4^(k−1)) < (5/9) · 4^k · C. If H(J) is larger, some i has i < F(i) < F(F(i)) < … for k steps. These are k + 1 different slots of one cycle. ∎

*Check.* The inequality in step 1 holds on **every** graceful line on 7 to 12 nodes: 0 violations in 1,296,176 lines ([`leaves.cpp`](work_cycle_A/leaves.cpp)).

### From above

The zigzag 0, N, 1, N−1, 2, … is a graceful line of the path with v at its end. On it π is "double, up to sign, modulo 2N − 1": with y = N − c, slot y goes to ±2y.
So its longest cycle divides the least r with 2^r ≡ ±1 modulo 2N − 1. For N = 2^s this is s + 1. **So the path on n = 2^s + 1 nodes, v at its end, has a line with all cycles at most log₂(n − 1) + 1**; with one more leaf on slot N, the path on 2^s + 2 nodes with v next to its end has the same bound. (Computed and equal for N = 2 to 1,499, [`zigzag.py`](work_cycle_A/zigzag.py).)

At those sizes the truth therefore lies between a multiple of log log n and log₂ n + 1.

## 3. Job 2 (a): paths, measured

### Exact, small sizes

[`spider.cpp`](work_cycle_A/spider.cpp) searches the slots, not the tree, and runs to the end, so it can say NO. Every line it finds is re-tested from the definition. Least possible longest cycle, by the position of v (1 = next to the end):

| nodes | v = 1, 2, 3, … |
|---|---|
| 7 | 3 2 2 |
| 9 | 3 3 3 4 |
| 11, 12 | 4 3 3 3 3 |
| 16 | 4 3 3 3 3 3 3 |
| 17 | 4 4 4 3 4 3 4 4 |
| 18 | 4 4 3 3 3 3 4 3 |
| 19 to 21 | 4 at every position |
| 22 | **5** 4 4 4 4 4 4 4 4 4 |
| 23 | 4 at every position |
| 24 | **5** 4 4 4 4 4 4 4 4 4 4 |

Exact for every position of v and 6 to 24 nodes. For v next to the end, bound 4 also fails at 25 to 29 (exhaustive). Counts for bound 4 at 18 to 24: 15, 9, 2, 4, 0, 1, 0; for bound 5 at 18, 20, 22, 23, 24, 25: 138, 240, 541, 642, 914, 1,274. All as in the write-up.
Lines with bound 5 exist for the path with v at its middle on 28, 32, 36 and 40 nodes (found at once).

**So the rise of the bound-5 counts at 18 to 26 nodes is not evidence for C5.** Those counts must end at 0.

### A solver that says NO at large sizes

Forget that the picture must be connected. Keep only: the slots 1..N split into cycles of length at most k; each slot has at most one child; slot 0 has at most two. Allow fractions of cycles. This is a linear program ([`lp.py`](work_cycle_A/lp.py), [`lp2.py`](work_cycle_A/lp2.py)); its answer is the least total number of children too many.
**If it is above 0, no path has such a line, wherever v is.** The NO comes with a list of whole numbers, one or two per slot, which [`certify.py`](work_cycle_A/certify.py) checks in exact arithmetic without the solver.

| bound k | v next to the end, exact search | linear program first says NO (v anywhere) | children too many, per node |
|---|---|---|---|
| 2 | none at 7 to 14 nodes | 10 | .21 |
| 3 | none at 11 to 14 | 20 | .080 |
| 4 | none at 22, 24 to 29 | 51 | .025 |
| 5 | first none not known | **148** | .0076 |
| 6 | | 513 or less (one size run) | |

* The per-node column is the slope at the largest sizes run.
* **Bounds 2, 3, 4: no path at all from 10, 20, 51 nodes on**, every position of v. (Each size separately to 130 for bound 4; from 11, 24 and 131 on, one certificate each covers all sizes.) At 30 to 50 nodes bound 4 was not decided here.
* **Bound 5: no path at 148 nodes and none from 329 nodes on** (one certificate for all sizes, [`k5_all.json`](work_cycle_A/cert/k5_all.json)). In between 149, 150, 151, 155, 161, 193, 225 and 257 were run, all NO; the other sizes were not. At 147 nodes and below the linear program says nothing.
* **Bound 6 fails too**, on the path with 513 nodes ([`k6_n513.json`](work_cycle_A/cert/k6_n513.json)), so raising 5 to 6 does not help.

One certificate covers all sizes because it works on the line cut into 128 or 320 equal blocks, with every sum rounded in the line's favour.

### The growth law

The sizes where the linear program starts to say NO are 10, 20, 51, 148: factors 2.0, 2.6, 2.9. The surplus per node falls by factors .38, .31, .31. That is what **longest cycle ≈ log n, base about 3** would look like. **Observation** on four values, no more. Argued: at least a multiple of log log n. The gap between the two is open.

## 4. Job 2 (b): other families

**One rule covers all thin trees.** Children too many on slots ≥ 1, plus those beyond two on slot 0, add up to (number of leaves) − 2. So the linear program bounds the leaves of *any* tree. From the four all-sizes certificates, for every tree on n nodes and every v:

| all cycles at most | the tree has at least this many leaves | so trees with at most 3 leaves fail from | at most 10 leaves from |
|---|---|---|---|
| 2 | .164 n − 3.5 | 41 nodes | 84 |
| 3 | .0585 n − 4.0 | 120 | 240 |
| 4 | .0150 n − 4.6 | 508 | 974 |
| 5 | .0041 n − 4.7 | **1,867** | **3,562** |

(The constants are generous; the true sizes are far smaller.) **So C5 is false for largest degree 3 as well:** every three-legged spider on 1,867 or more nodes. Test on every graceful line of 7 to 12 nodes: the fewest leaves with bound 2 is 2, 3, 3, 3, 3, 3, never below the rule.

**Small sizes, exact** (v at the centre; "clock" = 12 seconds ran out):

| family | least longest cycle |
|---|---|
| broom, v with 2 leaves and one leg | 3 at 8, 2 at 9, 3 at 10 to 14, **4 at 15 to 25**, at least 4 at 26 to 28 (clock) |
| broom, v with 3 leaves and one leg | 2 at 8 to 11, 3 at 12 to 18, 4 at 19 to 21, at least 3 at 22 to 28 (clock) |
| three equal legs | 3 at 10 to 28, 4 at 31 (every third size) |
| legs 1, a, about 2a | 2 at 10, 3 at 13 to 22, 4 at 25 to 31 (every third size) |

More leaves delay the growth and do not stop it. This is what the leaf rule says.

**Caterpillars and combs with largest degree 3** ([`satck.py`](work_cycle_A/satck.py), a yes/no solver, exact where no "?"; worst v of largest degree):

| family | nodes | least longest cycle, worst v |
|---|---|---|
| comb, a leaf on every inner spine node | 8, 9, 10, 12 | 2 |
| | 11, 13 to 16 | 3 |
| a leaf on every third | 8 to 10 / 11 to 15 | 2 / 3 |
| a leaf on every fifth | 10 / 11 to 13 | 2 / 3 |

Beyond these sizes the clock ran out. **For full combs the growth is not settled.** Half their nodes are leaves, well above every line of the leaf rule, so neither §2 nor the linear program says anything. A caterpillar with a leaf on every q-th spine node has about n/(q + 1) leaves: large ones fail bound 2 from q = 6 on, bound 3 from q = 17, bound 4 from q = 66, bound 5 from q = 242.

## 5. Job 2 (c): how far C5 survives

* **False:** the path on 148 nodes, any v (certificate [`k5_n148.json`](work_cycle_A/cert/k5_n148.json)). Largest degree 3: three-legged spiders on 1,867 nodes and more. Every largest degree: §2.
* **Still alive:** I found no tree with many leaves that needs 6, and no small one. The write-up's exhaustive range (18 nodes) was not repeated. For paths below 148 nodes no failure is known and the question is open past the sizes searched (the write-up has nearly all positions of v at 40); for bounds 2, 3 and 4 the real failure came at .4 to .7 of the size where the linear program starts, which would put it near 60 to 100 nodes. That is a guess.

**Where to look next.** (1) A bound of the form c · log n. The zigzag gives it at n = 2^s + 1 for v at the end; other sizes and other v are open. (2) Trees where at least a fixed share of the nodes are leaves: there a fixed bound is not excluded, and combs are the first test. (3) Closing log log n to log n in §2: the loss is the factor 4 in step 4.

## 6. What is exhaustive and what is not

| | |
|---|---|
| Argued, not refereed | §2; the leaf rule and all-sizes certificates of §3 and §4 |
| Exhaustive | break test to 12 nodes; paths, every v, 6 to 24 nodes; v next to the end, bound 4, to 29; brooms and spiders where a number without "at least" stands |
| Certified in whole numbers | bound 5 at 148, 151, 155, 161, 193, 225, 257 nodes; bound 6 at 513; all-sizes certificates for 2, 3, 4, 5 |
| Solver bound in floating point only | bounds 2, 3, 4 at single sizes (10 to 41, 20 to 61, 51 to 130 nodes); bound 5 at 149 and 150 |
| Sampled | random lines of §1; three-legged spiders (every third size) |
| Clock ran out | marked "?" or "clock" |

## 7. Commands

```sh
cd tools/meet/referee/work_cycle_A; mkdir -p out; pip install highspy numpy python-sat networkx
for p in lemma leaves spider; do g++ -O3 -march=native -w -pthread -o out/$p $p.cpp; done; g++ -O3 -march=native -shared -fPIC -o price.so price.cpp
for n in 5 6 7 8 9 10 11 12; do out/lemma $n; done; out/lemma rnd 30 300 1; out/lemma rnd 80 100 1; out/lemma rnd 200 20 1; out/lemma rnd 400 4 1
for n in 7 8 9 10 11 12; do out/leaves $n; done; python3 zigzag.py
python3 certify.py cert/*.json                       # the NO answers, some 20 s
out/spider 4 90 1 1 20; ./pos.sh out/spider 22 1 20  # k secs mode legs: path on 22 nodes, v next to the end
./least.sh out/spider 12 1 1 12                      # broom
python3 lpall.py 4 44 75 6; python3 lp2.py 5 147 exact 50 x.npz; python3 mkcert.py x.npz 5 147 exact x.json     # N = nodes - 1
python3 satck.py comb 8 16 12; python3 satck.py cat3 8 15 12; python3 satck.py cat5 10 13 12
```
