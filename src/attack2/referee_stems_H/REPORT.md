<!-- Helper hand-back, saved verbatim by the coordinator. -->

I found no gap in any of the four arguments, and nothing was wrong. All machine checks agree, and the only fixes needed are wording.

**Verdicts**
1. README §20, Proposition 20.2 (layered labellings need J ≡ 0, 1 mod 4): **no gap found.**
2(a). k3/REPORT.md, Rule U (centre-0 growth placement of S(3,2,M), M ≥ 2): **no gap found.**
2(b). k3/REPORT.md, Rule E (one-run build, even M ≥ 2): **no gap found.** The one-run claim is stated rather than argued, but it is true and the reason is one line (fix below).
2(c). k3/REPORT.md, the natural opening works only at M = 3: **no gap found.**

**1. Proposition 20.2, equation by equation**
- The mid–hub lengths are JM+1..JM+J, because the centre–mid lengths are the top J and the leaf lengths are 1..JM by definition.
- Σ mids − Σ(mid − hub) = [J²M + J² + J(J+1)/2] − [J²M + J(J+1)/2] = J². Correct.
- Σ_leaves(leaf − hub) = [(JM+J)(JM+J+1)/2 − J²] − M·J². Correct.
- 2D = JM(JM+1)/2 − (JM+J)(JM+J+1)/2 + J²(M+1) = (J² − J)/2, so D = J(J−1)/4. Correct.
- At M = 0 the implication still holds, so no boundary problem.
- Machine check: all four identities hold exactly for J < 60, M < 60.
- Own exhaustive search: graceful labellings with the centre at 0 and the mids on the top J labels, counting the layered ones.
  - J ≡ 2, 3 (mod 4), zero layered in every case: J=2, M=1..6, 8, 10; J=3, M=1..6; J=6, M=1, 2; J=7, M=1. J=7, M=2 timed out.
  - Some non-layered labellings do exist, for example J=3, M=3 (18) and J=6, M=1 (3938). The proposition does not exclude these.
  - J ≡ 0, 1 (mod 4), layered labellings exist: J=4, M=1 (12) and M=2 (64); J=5, M=1 (44); J=8, M=1 (28724). So the condition is not vacuous.

**2(a). Rule U**
- I went through it line by line: the labels partition 0..m, the eight long edges are m..m−7 each meeting a vertex already met, and the leaf lengths are the odd numbers 1..2M−1, the even numbers 4..2M, then 2 and 2M+1..3M−2, which together are 1..m−8.
- Growth needs m−7 = 3M−1 > 2M−1, which holds.
- Smallest case M = 2: B's block {8..7} is empty and everything still works.
- M = 1 fails. As I code it, B gets 2 leaves and label 5 is used twice (A's m−4 and C's leaf).
- Machine check for M = 1..400: shape, bijection onto 0..m, lengths 1..m, growth by both the sequential test and the Theorem 7 heap test. It passes for every M ≥ 2 and fails only at M = 1. The most runs of unused labels at any step is 3, as claimed.

**2(b). Rule E**
- Line by line: x = M/2 + 2 lies in 3..M+3 exactly when M ≥ 2. X has M−1 top leaves plus x, Y has {3..M+3} without x, and Z has M+5..2M+4.
- The lengths match the report's eight-step order. Hub M+4's lengths 1..M+1 minus (M+4−x) = x are completed by hub 0's length x.
- Growth (rooted at the hub at 0) holds: m−M+1 > m−M > m−M−1 > M+2, and m−M−2 > 2M+3.
- Machine check for M = 1..400: passes at every even M, fails at every odd M, and the unused labels form exactly one run at every step.

**2(c). Natural opening**
- Forced steps, all confirmed:
  - The centre goes to 1, because the only other target, 2m−2M−1, is above m.
  - P goes to m−M−1.
  - Shifting gives t = 2M+4 and free cells 1..t−1.
- Case h1 = 1: the next length t−3−j is at least 2 because j ≤ M ≤ 2M−1, and its targets y, 1 and y+L′ are all used or too high. Dead.
- Case y = t−1:
  - h1 = 2 dies at length t−3, because both t−1 and 2 are taken.
  - With k = M, h1 would land on cell M+3, which is h2's lowest top leaf.
- End game: d = k+2 and s = 2M−1−2k ≥ 1.
  - Peeling is forced: lengths s+1..s+d−1 go from hub 1 to cells s+2..s+d, and the top cell goes to q with length s.
  - When 1 ≤ s < d, length d can be made neither from 1 (cell q is taken) nor from q (q+d is out of range, q−d = 1 is taken).
  - Since s + 2d = 2M+3, d must divide 2M+3. The quotient e is odd and at least 3, and d ≥ 3 because d is odd.
  - h1 gets at most (e−2) + (d−1) leaves, so (d−2)(e−2) ≤ 1, giving d = e = 3, M = 3, k = 1.
- My own enumerator (one placement per automorphism orbit) agrees with every count and opening-table entry in the report for M = 1..11, and gives 2236128 at M = 12.
  - The natural opening (or its mirror) occurs only at M = 3, for M ≤ 10. At M = 3 it occurs twice, one solution and its mirror.
  - At M = 1, all 10! labellings by brute force give 48 = 8 × |Aut|, and the orbit-weighted labelled totals match exactly up to M = 10.
  - Rule U appears for every M = 2..12. Rule E plus its mirror are the only one-run placements for M = 2, 4, 6, 8. At M = 10 and 12 there are exactly 2 one-run placements and Rule E is among them, but I did not print whether the other is its mirror.
- A direct search of the full natural opening finds no completion for M = 1..40 except one at M = 3 (centre 1, mids 12, 11, 10, hubs 0, 5, 2, which matches k = 1).
- End game alone, for every M ≤ 40 and k ≤ M−1: without leaf counts it is solvable exactly when d divides 2M+3 with e ≥ 3; with counts, only at M = 3, k = 1.

**Wording fixes before the README can say "Proved"**
- **Proposition 20.2:**
  - Say that the mid–hub lengths are JM+1..JM+J because the leaf lengths are 1..JM.
  - Define D as "Σ (hub − leaf) over the leaves labelled below their hub". "Total length of the leaves" reads as if leaves have lengths.
  - Show the line 2D = JM(JM+1)/2 − (JM+J)(JM+J+1)/2 + J²(M+1).
  - Replace the status "argument written; one referee found no gap" with Proved, and the sentence saying it "needs a second referee".
- **Rule U:**
  - State that M = 1 fails because label 5 is used twice (A's m−4 and C's leaf 5), rather than "−1 block leaves".
  - Note that Theorem 20.3 (J = 3) and Corollary 20.5 already cover S(3,2,M) for all M ≥ 1. Rule U is a second, different family (hubs 2, 3, 4 on mids m, m−1, m−3), not new existence, and the report's "Consequence" adds nothing beyond 20.5.
- **Rule E:** replace the bare "the free cells stay one interval" with the reason. Each length takes the highest or lowest free cell: the top leaves and the mids come down from m; the centre at 1 and hub 2 come in at the bottom (cells 0 and 2 are the hub and centre's mid on the far side); Z's leaves and hub M+4 come down from 2M+4; then cells 3, 4, …, M+3 fill upward, including x, because M+4−x = x.
- **(c):**
  - Say the result is up to mirror.
  - Say that "mid at m−M, centre at 1" are forced rather than assumed.
  - Spell out the two dead ends: in case h1 = 2 the following length needs cells t−1 or 2, both taken; and length d needs cell q or q ± d.
  - Write s = 2M+3 − 2d explicitly before "d divides 2M+3".
  - Merge the cases s = d−1 and s ≤ d−2: the "length d" argument covers every 1 ≤ s < d.
  - Add "d, e odd, so d, e ≥ 3".
- Everything else in the report is Observation, with the bounds it gives: the counts, C(2M−3, M−2), odd M needing three runs, and Rule E being the unique one-run placement (my search confirms this for M = 2, 4, 6, 8).

I did not read the other referees' reports, edited no other files, committed nothing, and started no subagents. The binaries were built in the scratchpad and deleted, and there is no `__pycache__` left.

Files are in /home/user/graceful/src/attack2/referee_stems_H/ (the directory is gitignored):
- check_rules.py
- s32enum.cpp
- natural.py
- layered.cpp
