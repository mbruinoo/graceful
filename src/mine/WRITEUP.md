# Mining the scratch store

**What was found.**

1. **Rule M is false.** "Some chain keeps a dot of largest demand on an end dot of every line" (class A), an Observation to 17 dots in [`src/opening`](../opening/WRITEUP.md) and the
   notebook's leading whole-chain rule, **Fails** at 29 dots on the spider S(4,12,12), and on S(3,13,13), S(4,9,19), S(5,14,14), S(6,14,14), S(13,18,22). All of them have class A chains; none of
   those chains obeys M. Two programs that share no code exhaust S(4,12,12) and S(3,13,13). All three-legged spiders on 28 dots or fewer obey M; other trees on 18 to 28 dots were not searched in full.
2. **No rule about how much waits at the ends survives.** Weaker forms die on the same spiders: "or on the shortest bracket under a common gap", "a dot of largest demand has a port",
   even "an end dot has at least a quarter of the largest demand" (**Fails**, S(4,9,19), 33 dots).
3. **Any fixed bound on how many dots wait must fail, and pathwidth is why** (§3, argued). The bound that grows with the tree survives. **W: some class A chain never has more than
   pathwidth + 1 dots waiting.** **Observation**, all trees on n ≤ 15, and no counterexample among larger ones. "Pathwidth" alone in place of "pathwidth + 1" **Fails** at 11, on S(2,2,2,2,2).
4. **The path law** ([`PATHLAW.md`](PATHLAW.md), argued, not refereed): on any graceful line a dot takes a bare path of length 0, 1, 2 or for ever. For ever happens at exactly two kinds of place: an
   end dot, or a dot of the length-1 bracket while some gap lies under every bracket. This came straight out of the stored tables. No exception on all graceful lines to 13 dots.
5. **Buried stays buried, and a depth bound** (same file, argued, not refereed). No move makes a non-special dot special. So a missing branch of depth h below a buried dot, with r dots missing in all, can only be
   finished if 4h ≤ 3r + 2. The rule never contradicts a stored or tested verdict, at any size.
6. **49 trees that kill most rules** ([`universal.py`](universal.py)). `./kill.sh A RULE` tries a new rule on those with 60 dots or fewer, often in seconds. The dangerous shapes are spiders with two or three long, nearly equal legs, and
   the smallest trees of pathwidth 3 and 4. Exhaustive runs to 17 dots did not see either.

**Argued** (written here, not refereed): the path law, buried stays buried, the depth bound (PATHLAW.md), the pathwidth argument (§3). **Only checked**: everything else.
None of it has been searched for in the literature. Expected results, written first and often wrong, are in [`expected.md`](expected.md).

*What it means for the induction.* M was attractive because it is one sentence about one dot. Legs break it: two long legs must both be fed, only one tip can be the heavy end dot, and the path law says a tip that is
not special cannot run alone for more than two steps. What is left of the idea is the *number* of open places, not their weight.

---

## 1. Survived tests outside the store

| statement | how tested outside the store | status |
|---|---|---|
| Path law: 0, 1, 2 or for ever | every graceful line, 4 ≤ m ≤ 13 (8,733,628 lines at 13) | argued, not refereed |
| Only a bare path of 3 or more is missing: live iff it hangs at a special place | consequence; all exact tables, random trees 16–30 | argued, not refereed |
| Buried stays buried | 2,105,838 class A moves (n = 7–10) and 1,043,445 class N moves (n = 10) | argued, not refereed |
| Live implies 4h ≤ 3r + 2 (class T: 3h ≤ 2r + 2) | all exact tables, random trees 16–30: 4,023 rows break the bound, all dead | argued, not refereed |
| W: at most pathwidth + 1 dots wait, class A | all trees n ≤ 15; the 48 listed trees to 60 dots: 47 found, 1 undecided; 60 random on 20–30: 59 found, 1 undecided; 60 random on 40–60: 43 found, 17 undecided | **Observation** (n ≤ 15) |
| Caterpillars (pathwidth 1) with a single dot waiting, class A | all on 12 and 13 dots; 1,054 of 1,056 on 14, 2 undecided | **Observation** (n = 12, 13) |
| Every waiting dot at a special place: live in 0.97–0.99 of openings (A), 0.93–0.99 (N) | exact tables n ≤ 10 and random trees 16–30 (0.99, 0.95) | a rate, not a rule |

A model that reads 12-dot rows carries over: trained on stored openings it orders random 16–30 dot openings with AUC 0.949 (A) and 0.933 (N); Q alone gives 0.658 and 0.678.
Among readable numbers the best is the depth of the deepest branch missing below a buried dot. The live share in A falls 0.97, 0.76, 0.52, 0.24, 0.10, 0.01 for depth 0 to 5.

**Turning over.** Take the left and right halves at a common gap and exchange them. Length d becomes m − d, ends change places with the length-1 bracket. The image of Q under this,
"largest demand on the length-1 bracket under a common gap", predicts live lines as well as Q does (12-dot openings, class A: Q only 0.86, twin only 0.92, both 0.99, neither 0.41).
"Turning over keeps the verdict" **Fails** (class A, tree 1-0 1-2 0-3 0-4 0-5: line 4 3 1 5 0 dead, 5 1 3 4 0 live). But in every exact table to 10 dots as many lines go live to dead as dead to live.

## 2. Seen only in stored data

* **Duplicates.** The 400,000 stored 12-dot openings are 271,416 pictures once equal branches are not told apart. At 10 dots, class A: 331,223 lines, 58,062 pictures. Near-stars dominate raw averages; several early
  regularities were only this. Dedupe first ([`dedupe.cpp`](dedupe.cpp)).
* **Lines reachable under M** (121,293 pictures, 9 to 11 dots): no invariant beyond consequences of M.
* **Chains with moves** (39 chains on 30 dots from [`src/laststep`](../laststep/WRITEUP.md) and [`src/bareleaf`](../bareleaf/WRITEUP.md), all replayed): no normal form.
  Up to 11 buried dots wait at once, M holds on 154 of 688 lines, and of 404 two-leaf moves 195 split into two single inserts, 188 are true pairs made while some single insert was open, and only 21 came when no single insert was
  possible. These chains keep a prescribed dot on slot 0 and were built by a randomised search, so this says what a chain may look like, not what it must.
* The "throat" of `src/bareleaf` (a gap under every bracket) is the common gap here. Their throat lemma keeps peels there, and the path law says such a place feeds a path for ever.

## 3. Why every fixed bound on waiting dots fails

*A dot waits if it is placed and still has a missing branch.* Take a chain on which at most w dots wait on every line.

1. List the dots of T in the order they are placed; write the two dots of a two-leaf move one after the other.
2. After each dot of the list, count the listed dots that still have an unlisted neighbour. After a whole move this is at most w. Halfway through a two-leaf move one dot more is listed than on the line
   before; it may wait, but no older dot starts to wait. So the count is at most w + 1.
3. The least possible maximum of this count over all orders is the vertex separation number, which for every graph equals the pathwidth (**Classical**, Kinnersley 1992). So pathwidth ≤ w + 1. ∎

Trees of every pathwidth exist: join three copies of the smallest tree of pathwidth k − 1 at a new dot, giving 2, 7, 22, 67, 202, … dots. So each fixed w fails at some size, in every class. In practice sooner:

| rule, class A | holds for all trees to | killed by |
|---|---|---|
| at most 2 wait | 10 | S(2,2,2,2,2), 11 dots, exhausted |
| at most 3 wait | 15 | Sep4, 67 dots, exhausted |
| at most 4 wait | – | Sep4, exhausted |
| at most 2 buried dots wait | 15 | S(12,12,12,17), 54 dots; Sep4 |
| at most 4 buried dots wait | – | none known; Sep4 has such a chain |

Step 3 also bounds W from below: every tree needs at least pathwidth − 1 waiting dots at some moment, so W is within 2 of the least possible. A practical use: at equal time (5 s, 60 random trees on 40 to 60 dots)
depth-first search found a chain for 40 without a rule, 48 with M, 43 with W's bound (8 s) and 54 with "M and at most 3 buried dots wait". One run, so indicative only.

## 4. Kills

All in class A unless marked; `K` = smallest failure over all trees, otherwise the tree is only the smallest one *known*. Rule names are those of [`chain.cpp`](chain.cpp).

| candidate for every line of some chain | killed by |
|---|---|
| M (`Q`) | S(4,12,12), 29; in N: K 14 (known from `src/opening`) |
| M or its turned-over twin (`Q/Qstar`), M or largest demand on the length-1 bracket (`Q/Qshort`) | S(4,12,12), 29; `Q/Qshort` in N: K 16 |
| an end dot, or a special dot, has at least 90, 75, 50 % of the largest demand | among the long spiders of §0 item 1; 25 % on an end dot: S(4,9,19), 33 |
| a dot of largest demand has a port (`port`) | S(4,9,19), 33; in N: BIG17, 17 |
| at most 1 dot without a port waits (`portless=1`) | S(4,9,19), 33; in N: K 15 |
| only special dots wait (`bur=0`) | K 9 |
| branches missing below buried dots have depth ≤ 1, 2, 3 | S(4,4,4) (K 13), S(5,5,5) (16), S(5,9,11,24) (50) |
| at most 1, 2 dots missing below buried dots; at most 4 | K 12, K 13; S(5,5,5), 16 |
| at most 1 buried dot waits; at most 2 | K 13; S(12,12,12,17), 54; in N: BIG17, 17 |
| at most 2 inner dots wait (`inwait=2`), at most 2 that are neither end nor centre (`offwait=2`) | S(12,12,12,17), 54 |
| `offdem=2`, `offdem=3` | S(5,5,5), 16; S(5,9,11,24), 50 |
| `portlessdem=2`, `bigport=3` | Star3(5,5,4), 18 |

Kills of line-by-line statements:

| statement | killed by |
|---|---|
| class T: buried dots of live lines miss branches of depth at most 3 | one stored live line with 7 dots missing and depth 4 |
| live implies 2h ≤ r + 2 | class N, r = 5, h = 4 |
| both end dots wait and M's twin holds, so live (A) | 12 dots, line 10 1 2 0, tree 1-0 1-2 1-3 1-4 1-5 1-6 0-7 0-10 7-8 7-9 10-11 |
| every waiting dot is special, so live (A) | 8 dots, line 5 0 4, tree 1-0 1-2 1-3 0-4 0-6 4-5 6-7 |

**An almost-wrong turn.** The first independent run found chains for S(4,12,12). It also allowed a two-dot *path* to go in as one move, which the README's class A does not (both leaves hang on old dots).
With that extra move M holds on S(4,12,12), S(3,13,13), S(4,9,19) and S(5,14,14), and still fails on S(6,14,14), 35 dots (`qcheck.py P Q 6 14 14`; one program only).

**As a search guide** (100 dots, 60 benchmark trees, class A, 15 s, one seed): bonus for M 37 found, for M or its twin 35, penalty for buried depth 35 and 33, none 29. No better guide than M was found, false or not.

## 5. Inventory of the store, and a wish list

At the first fetch (21 Dec 2026, about 21:00 UTC), all from `src/opening` apart from the smoke test:

| kind | rows | what |
|---|---|---|
| `opening` | 400,000 | 12 dots, classes T, N, B, A, exact verdict; half live by design, so rates need care |
| `opening_summary` | 8,290 | per tree, 5 to 14 dots |
| `dead` | 28,599 | 1,750 sampled at 30–50 dots; 26,603 with 3 or 4 dots missing, 5 to 14; 246 start edges, 7 to 14 |
| `line` | 5,006 | sampled, live or undecided, 30–50 dots |
| `mreach` | 404 | all lines reachable under M, class A, 9 to 11 dots |
| `kill`, `stat` | 39, 1,035 | |

Added by this folder: 71 rows of kind `kill`, 49 of kind `universal`, and the file `mine/random_verdicts_16_30.tsv.gz` (use its second `blob` row; the first lists the wrong classes).

**Wish list for later workers.**

1. Save one row per *picture* (equal branches not told apart, up to reflection), or give the multiplicity.
2. Sample trees evenly, not lines, or store the weight. A tree with many symmetries otherwise swamps the table.
3. Mark undecided rows as such, with the time limit.
4. For chains: say what was prescribed and how the chain was found, and store several chains per tree, shortest search first. A normal form can only be seen against the alternatives.
5. For kills: "smallest" or "smallest known", and whether NONE was exhausted.
6. Test every rule on trees of 30 to 60 dots before calling it a survivor. Seventeen dots is too small for two long legs.

## 6. What to try next

* **W with the depth bound**: is there a build order read from a path decomposition (main path on the ends, the side trees braided in)? Pathwidth 1 is the caterpillar, one waiting dot, both ends.
* **Referee** PATHLAW.md. If it stands, it prunes every search at no cost.
* A first tree of pathwidth 2 and *all* sizes: spiders with three legs, built with three dots waiting.

## 7. Queries

```sql
select kind, run, count(*)::int c, min(n) lo, max(n) hi from scratch group by kind, run;
select data->>'class' cls, data->>'live' live, data->>'size' size, data->'line' line, n, tree from scratch where kind='opening' and id > $1 order by id limit 24000;
select id, run, tree, n, data from scratch where kind='chain';
select data->>'rule' rule, n, tree, data from scratch where kind='kill' and run like 'src/mine%';
```

[`fetch.sh`](fetch.sh) and [`mreach.py`](mreach.py) page through the store; both need `SCRATCH_URL`.

## 8. Commands

```sh
pip install numpy scikit-learn networkx
bash mkops.sh; for p in feats dual decide chain inherit twopaths path dedupe; do g++ -O2 -w -o $p $p.cpp; done; g++ -O3 -march=native -fopenmp -o conj conj.cpp
mkdir -p out; for n in $(seq 5 16); do python3 ../gentrees.py $n | awk '{for(i=1;i<NF;i+=2)printf "%s-%s ",$i,$(i+1); print ""}' > out/trees$n.txt; done
./path 13 8                                                 # path law, all graceful lines on 13 dots
./inherit A < out/trees10.txt                               # buried stays buried
python3 qcheck.py A Q 4 12 12                               # M fails, independent program (3 s); P allows the two-dot path
python3 spid.py 21 31 | ./chain A Q 4 | python3 -c "import sys; print(sum(l.startswith('NONE') for l in sys.stdin))"
bash tourney.sh A 7 15 waiting=3 burone=2                   # first failing size over all trees
bash kill.sh A burone=2                                     # the universal list
bash wtest.sh out/trees15.txt 30                            # W, each tree with its own bound
python3 pathwidth.py test                                   # pathwidth against brute force
python3 chains.py out/chains_all.jsonl                      # stored chains (third query of §7, one JSON object per line)
bash rnd.sh A 300 1; bash exact.sh "A N" "8 9 10" 9; python3 buried.py; python3 model.py A
bash bench.sh 15 1 4 Q ./op "--qw 1000"; python3 ../bigbuild/summarize.py out/b_*_s1.res
python3 save2.py > out/kill2.jsonl                          # re-runs each later kill before writing its row
```
