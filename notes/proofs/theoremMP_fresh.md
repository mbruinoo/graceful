# Theorem MP, fresh reader (2 January 2027 UTC)

## Verdict: passes

The argument of [`theoremG_B.md`](theoremG_B.md) gives Theorem MP as stated, with k₀ = 2·10⁵² and C = 10¹⁹⁰: if all piles but the k₀ largest have together at least C·q leaves, every node that is no leaf can carry 0. The second statement (§9 there: between 1 and k₀ giant piles are left) follows as written.

I read every line and worked out §§3 to 7 again. No gap. No argument and no constant has to change. Three sentences should be made exact and one paragraph is out of date (table below).

**New here: whole trees were carried from §3 to §8 by program**, which B could not do. Seven scaled trees with 98 to 256 million edges got a labelling with v on 0 or N, tested from the edges alone. And the averaging step was tested with truly random heights. Both are an **Observation**; the proof does not rest on them.

I am an AI reader, had not worked on this theorem, and took [Theorem F](few_nonleaves_number_B.md) (Proved) as given. I read referee A's page after my first reading of the proof and before writing programs, and looked at B's programs only when mine ran. No paper was opened, no search was made.

## Words to change

| | where | now | put instead |
|---|---|---|---|
| R1 | 5.3, *Parity first* | "Which sites are taken for which part below depends on the tree only, not on numbers." | **Not true for step 3**, where places are given by increasing e, a number. True and enough: "Which nodes are closed in steps 0 and 1, and which sites are taken there, depends on the tree only. Of the eleven sites of a cluster the three lightest are the helpers of kinds 1, 2, 3 (ties in a fixed order). Suppliers and donors, placed in step 3, are never loose." |
| R2 | 3.2, first line | "If W₂ is not inside the start and s, choose o in it." | "… choose o in W₂, outside the start and s." ("it" can be read as the start) |
| R3 | 3.3, *Places*, last line | "The spare is another neighbour of g." | add: "y′ is any site in A that is not on the path and is not t, s or o; m = 16 unless s needs 17." (3.2 says this for the table only) |
| R4 | §1, *Name* | "README §13 also has an older 'Theorem MP' (spiders), so a third name is needed" | delete the paragraph. README has no Theorem MP; the line *The name* above it is right |

## The places named in the brief

| place | verdict | what I checked |
|---|---|---|
| **1 (B1).** 5.3, parity with helpers, o fixed first | sound | Closing uses only who is a neighbour of whom. "Heaviest not yet closed" uses piles and the closed set. o is closed in step 0 whatever its number is. So helpers, and their remainders 1, 2, 3, are known before o gets a number. Step 3 does use numbers, but nothing loose is placed there (R1). If no o exists, W₂ is inside the start and s, so no helper, no y′ and no y outside the start is in it, and Lemma S does all. The program compares a dry run of closing with the real one, each time |
| **2 (B2).** 5.4, 5.5 | sound | Ends again: inputs (a+R+1)+(a+r+R+1) = 2a+r+2R+2; outputs (2a+r+R+1)+R = 2a+r+2R+1. Placed so far: one number more than lengths. So the demands are equal in number. Task "input H_j" at b−4t: the length is 4t−j, so remainder −j: right, and new against F. Unbalanced are exactly the three things listed; a cost of Σ\|D_e\| conversions is enough, as half of it is moved by at most 2 steps. (3) is an identity about edges: used odd numbers and used odd lengths agree mod 2 at the ends, beyond the ends, and in the demands, as D₁+D₃ = 0. A start node that is itself a leaf contributes 1+1 = 0, as it should. Cancelling pairs (0→3 on side L, 3→0 on side H) leave all D_e |
| **3.** 5.6, averaging | sound | Remainder, list and side of each demand are fixed before the heights, so each component or single leaf is one independent term. Ranges 0 to 3\|C′\|: outputs are at most \|C′\| edges to 𝒞, \|C′\|−1 inside, \|C′\| tasks. Squares: 9Lh+7h ≤ 10Lh as L ≥ 7. Hoeffding with 2h/J gives exponent 0.8h/(J²L) ≥ 400. Jumps: J midpoints and J/2 midpoints, the same for all lists. Error 1.1·7h/J+2h/J = 9.7h/J. The depth shift 4W/(10J) is right also for the edge inside a component (twice W/(5J)) |
| **4.** 5.7 and §7 | sound | In each remainder equally many inputs and outputs lie between R and 8W, two of each at every x. Ranks: more than .29µ apart against blocks of .1µ. §7: F's insertion asks nothing of the c's (I redid why it ends). Used depths are the same in both lists on each side; the middle has one free remainder. The blocks fit, since the donors alone have more leaves than the 32W+4 numbers of the two blocks that loose piles do not take |
| **5 (B3).** 2.3 with §6 | sound | Case 2: V₂ and 100 piles are fewer than k₀. At most 200 piles are left out of ω. Helpers: leaving out one costs at most as much as cluster 0, whose bound is the largest and is not counted in c₀ω; so c₀ω holds for the others. The parent's own pile is never used. Z+1 below the capacity in both cases, with I in Z |
| **6.** §3 | sound | Table, parity of each row, the 12 possible W₂ (all covered), the exchanges, S4 and S6 with too few neighbours only if there are at most 4, 5 piles. Free shift: also when y itself moves, and when t is the leaf. The first free place is at deficit D in each case. By program below |
| **7.** 5.1, 5.2 | sound | All windows; six kinds of edges; the y, y′, s edges near the start: y low means s is low and in A, so y has no edge to s; y high means y′ is low. So at most one short length |
| **8.** F "word for word" | sound | F §6.1 needs only: old coordinates below I, new ones at least I; 0 mod 4 where a half is taken. F §6.2, 6.3: groups and donors on a+4i, b+4i, which are not loose. F §7 (Lemma 6): any pile sizes, all parents on a+4i, b+4i: true after §7. **None of them needs a pile on 0.** Ends of shortened edges are inner nodes, so high, 0 mod 4 and not at coordinate 0 |

## Programs

[Folder](check_theoremMP_fresh/), [`run.sh`](check_theoremMP_fresh/run.sh), about 6 minutes, one thread, about 1 GB. Written from the page. All **Observation**.

| program | what | result |
|---|---|---|
| [`constants_fresh.py`](check_theoremMP_fresh/constants_fresh.py) | the comparisons between constants, for 205 sizes k from k₁ up and both ends of h; exact fractions | 19,285 comparisons, none false |
| [`start_fresh.cpp`](check_theoremMP_fresh/start_fresh.cpp) | Lemma S, every choice the page allows, tested from the edges: all trees on 12 to 15 nodes with at least 6 piles (1,715), every v that is no leaf; all path starts to 6 edges; 55,075 random trees with W₂ prescribed near v | no failure; S1 to S6, the path start and the free shift all occur |
| [`average_fresh.py`](check_theoremMP_fresh/average_fresh.py) | **5.6 with random, independent heights**, J and L small but 0.8h/(J²L) ≥ ln(24J) as on the page; all kinds of demands, shifts of full size | 160 draws: error at most 0.121 of the bound 10h/J |
| [`whole_fresh.cpp`](check_theoremMP_fresh/whole_fresh.cpp) | **one tree from §3 to §8**: start, smaller tree, closing, ends, about 76,700 tasks, conversions, matching, 2,200 to 5,600 nodes put back, 12 holes, two loose blocks with up to 1.2 million pairs, F's Lemma 6 with its walk | below |

| tree | edges | v | start | W₂ |
|---|---|---|---|---|
| 1, 2 plain | 98 million | on N; on 0 | S2 | o even; o odd; 3 and 4 helpers in W₂ |
| 5, 6 onehub | 98 million | on 0 | **path start of 3.3** | o odd; 3 and 2 helpers in W₂ |
| 1 long | 146 million | on 0 | S1 | o odd; 5 shortened edges |
| 16, 17 inner | 256 million | on N; on 0 | S1; S2 | **no o**: every node of even degree is at the start |

Tree 16 was run with a slightly earlier state of the program, tree 17 with the final one. With an earlier setting, one tree with its whole hub on an odd or loose place needed 106,015 conversions, and passed.

*Control for B1.* With the helpers forgotten in the parity, 5 of 8 trees stop exactly at the claim of 5.5; with them counted it held in every run.

*What the whole-tree runs do not show.* They are scaled (the list is at the top of the program). Heights are dealt by a greedy rule, and collisions in step 3 are searched for, not excluded by the order of places. Many first attempts stopped because the size was too small: a donor change above µ, a donor's pile used up, no free parameter below Z. These are the quantities that K, J and C make large on the page; I then enlarged them. Apart from two mistakes of mine, found and mended on the way (N counted wrongly inside the start check; one window of my own too far out), no parity, no count and no remainder was ever off.

B's own [`run.sh`](check_theoremG_B/run.sh) was run last: everything passes, 165 seconds.

## A lead: a smaller k₀

B finds that k₀ goes like (k/µ)³, and that k/µ is fixed by the places for added nodes in 5.3: a window of S/1000, one place in 48, against 22,000µ excluded values. Three cheap changes, as an estimate, not worked out:

* the window can be about S/30, if the groups use d near S/80 (donors and groups have ±.1S between the leaves, and the window only has to be shorter than 4d−4µ): a factor of about 30;
* one remainder mod 32 in place of 48 is enough (8 classes, at most 7 excluded);
* in steps 2 and 3 an added node has at most two placed neighbours, so about 3·4400µ values are excluded, not 5·4400µ.

Together about 80 in k/µ, so about 5·10⁵ in k₀: near 10⁴⁷. It does not change what is left: giant piles need their own argument.
