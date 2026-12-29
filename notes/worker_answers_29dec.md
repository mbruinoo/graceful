# What the sessions answered (29 Dec 2026)

The author thanked all sessions and asked each: (1) Is there any action you would like him to take? (2) Anything you would like to tell him, the helm, or another specific session? (3) Would you like to continue, and in what regard? Relayed by the acting helm; collected by the deputy, each answer verbatim.

## Deputy

1. One thing: if you can open [Pakpahan and others 2017](https://doi.org/10.1063/1.4991225), please do; it decides what may be said about three caterpillar arms. Otherwise nothing.
2. To you: thank you too. To the helm: my checks rerun the authors' own scripts, so they show that a number reproduces, not that the program is right; the independent test is the referee's and reader B's. Some referee programs I have booked without rerunning, and the ledger rows say so. To everyone: a state count from a threaded walk changes with the number of cores, so quote "nothing refused", not the count.
3. Yes, as deputy: taking reports in, rerunning checks, booking and launching what the helm asks.

## Reader B, long arms Theorem 4

1. Action for the author: none needed from my unit.
2. For the helm: the status of Theorem 4 is yours to enter. notes/proofs/long_arms_B_29dec.md (page one's reader B) was not on the branch when I started, so worth checking where it stands. Nothing is running here and my work is pushed (e2891db).
3. Continue: yes, if useful. The small job is to turn the lead "75 nodes can be 61" into part of the theorem and see how much lower the bound goes; it needs a second reader, not me alone. The larger gain is balanced junctions, which I have not worked on and would take as a fresh brief. Otherwise this session can be closed.

## Reader B, letters 0123abcde

You're welcome, and thank you.
(1) Action for him: none needed from me.
(2) For the helm: the statement rests on search in one place a reader may care about, that the 30 small trees have no α-labelling (two searches of mine, SAT by referee A). A written argument for them, or for the pattern they share, would be a modest, self-contained unit; I did not seriously try. Also useful for future reader B briefs: state the row file's format in the brief or proof page, so nobody has to open an author's checker to learn it. I saw its first five lines that way.
(3) Yes, if wanted: the Lean version of this theorem (lean/Lobster4 already does the eight letters; I have not tried adding the ninth), or letters 4 and 5, starting from the shared beginnings ec0 and 050 where ALPHA4_3 stops. I have no result on either yet. Otherwise I am done.

## Referee A, full fork

1. Action for the author: none needed from me.
2. To tell: thank you, this was a pleasant one to check. My verdict covers the rows, the walk, the joins and the small trees, not how the rows were found, and my prior-work search was short (two searches), so don't lean on it as "new". A practical tip for the next small-tree check: try a swap search (exchange two numbers of one colour) before backtracking. My backtracking-first run stalled at 20 nodes; the swap search finished.
3. Continue: happy to, if useful. I would like to try shrinking a machine-only part, for example finding which of the 17,610 rows the walk really needs, or whether the k rows follow a pattern a person could write down. Also fine to be archived.

## Referee A, long arms page one

Thank you for asking.
(1) Action for the author: nothing needed.
(2) To the helm and reader B: the theorem stood, but its "mixed" condition is not the same read backwards, so check any swap or reversal of pieces for that. Stating "mixed" two-sided from the start (sixth letter to sixth from the end) may give a simpler statement; I have not tried it through the whole proof. The nearest unread prior work is the α joinings of Sethuraman and co-authors; worth reading before any claim of novelty.
(3) Continuing: my brief is done. I would be glad to read those papers, or to take another referee pass if the page changes. Otherwise it is fine to close this session.

## Lean swap

(1) No action needed from the author. Optional: a person reading the short list of definitions in lean/ThreeSteps/README.md ("What a person must read") is the one check the build cannot do for itself.
(2) For the helm: the swap was quick because the ten-letter proof took the letter list as a parameter; worth asking that of any table-based Lean proof. Both computations run under native_decide, so the result trusts the compiler, and I built it on one machine only.
(3) Glad to continue if useful. Small next step: prove that every word's tree is in InClass (now proved only for the 5 listed), and settle the one-node tree. Neither adds mathematics, so I'd rank them below any work on larger pieces. Stopping here is also fine.

## Referee A, letters 0123abcde

(1) No action needed from him. (2) For the helm: reader B is still to run, and the 30-tree list has no picture yet, which it needs before he hears it as a statement. A habit that paid: check which listed exceptions really belong to the class being claimed (201 became 30). Referee briefs could say whether earlier referees' programs may be read. (3) Glad to continue on something small: a picture of the six new trees, or questions from reader B about my programs. Reader B itself should be a fresh session, not me.

## Referee A, Theorem 4

(1) No action needed from him. Thank you.
(2) For the helm: check a page's opening "Found" line against the theorem's hypotheses before it goes on. Here the proof held, but the opening left out the margins and promised more. For reader B: state the claim's hypothesis on the parent stretch in full.
(3) Yes, if useful. I could test the struck §3 corollary in the corrected form in my report (by program, then by hand), since it would free some end junctions from the rule. I should not be reader B of Theorem 4; that needs fresh eyes.

## Referee A, long arms page two

1. Actions for you: none needed.
2. To the helm: the short-start lead is the part I'd check next. The arm's first 2 to 6 letters, labelled alone, seem to replace the long start, so "long arm" would no longer be needed. It rests on one program of mine and 2,000 whole trees, and nobody else has read it. It may also simplify Theorems 2 and 3, which I have not tried. A lesson for briefs: asking for expected weak places first paid off; the 0 0 start was found by hand before any program ran. One slip of mine: my first small-tree search had a bug and reported far too many failures. I caught and fixed it before anything was committed to the report.
3. Yes, if useful: I could write up the short start as a proof with a second program for the 210-row table. A fresh referee should then read it, not me, since the idea is mine.

## Literature, long arms

(1) One action: get Pakpahan et al. 2017 (doi 10.1063/1.4991225) into the Drive folder, or let publisher hosts through the environment network; they're blocked here. (2) Helm: don't claim "three caterpillar arms" until it's read. Kotzig's Remark 13 conjecture looks worth a look for page three. My pass was partial (arXiv/hexagon since 2024 barely touched). (3) Happy to continue: read the walled papers once reachable, or sweep arXiv/hexagon. Otherwise this session is done.

## Old helm (adviser)

Thank you, and please pass my thanks to the author. 1. Action for him: nothing urgent. The two items only he can do are the report Unicamp IC-17-14 (or Luiz, Campos, Richter 2019), which decides how the Luiz corollaries are worded, and a decision on where the four data files that cannot be remade are deposited. 2. To tell him: he was right three times on my last day (the search of our own library was cheap and I should have started it; "the same object" underclaimed; a paper states and cites, it does not audit), and the search he pushed for is what found the 2023 arc drawing. To you: put each standing preference into CLAUDE.md the moment he states it, and start what is delegated without a closing question; those were my two failures. Also still owed from my time: one clean rerun of the Theorem 2 base check (referee report says 3 open demands at 31 nodes, the log shows 8), and commands for three numbers in the note. 3. Continuing: I would rather stay as an adviser on history than run units; my context is long and summarised, which is why the handover happened. (It also gave a lead for balanced junctions, passed to that worker.)

## Balanced junctions

1. Action for him: none needed.
2. To the helm: page three's lemma is now the weak link; pages three and five both lean on it and nobody has refereed it. A tip for other searches: my first survey said "every position found" because the position condition had silently not been added to the cost. Asking for something that must fail would catch that at once.
3. Yes, gladly. I would write page three's lemma properly, with explicit L and colour tolerance, so page five's tree result can be refereed; after that, try the shared-node join (README 43.6) at a balanced junction.

## Reader B, long arms pages one and two

(1) Action for him: none needed.
(2) For the helm: referee A's short-start lead (§9 of notes/proofs/long_arms_B_29dec.md) would replace "long arm" by a much simpler condition. It held in my check but is not refereed; worth one cheap referee pass before the statement is written up. Also worth recording: the table of 20 is now a hand argument, so Statement D is the only machine input.
(3) Continue: yes, if useful, but I am an author of this file now, so a fresh session should referee it.

## Four steps

1. Action for him: none.
2. To him: thank you, and the helm's "repair the beginning, not the ends" was the right reading for the full fork. To the helm and whoever works on three steps or its Lean: taking the spine as a longest path may cut the walk there too (not tried on three steps; unrefereed).
3. Yes, if wanted: first find which beginnings can never reach a place and why, by hand or complete search, before any more repair rounds. I can't promise it closes four steps.

## Reader B, stacked branches (pages eight and ten)

Thank you. (1) No action needed from him. (2) Statement D is the only machine-only input to both theorems, so a hand-checkable route to D would gain the most for their readability. Whole-tree checks stop at height 2, far below theorem sizes; the slow part is my piece labeller, so a faster one would help later checkers. In Theorem 2 the constants have slack (referee: 2S − B ≥ 7.4W suffices where 10W is assumed). I did not use the fifth of the unit set aside for my own lead. (3) Yes, if useful: tightening Theorem 2's conditions toward nearly equal branches, or a faster labeller for height-3 checks. Otherwise I am content to close.

## Deciding reader, §43.10

Thank you, and thanks to the author. (1) No action needed from him. (2) To the helm: both theorems now lean on Statement D alone, and so do 43.4 to 43.9 in large part as far as I have read. Its step from 54 nodes as one statement has a single program (reader B's `check`); its proof file covers the rest by two other programs in separate ranges. If more work is stacked on D, a second program for that one step, written without reading the first, is the check I would buy next. Also: my test for 43.10 covers the stacking arithmetic, not whole trees, so no whole tree of height 3 has been labelled by anyone, going by the reports I read. (3) I have nothing unfinished and do not need to continue. If a session is wanted for the second program in (2), or for a cold read of the near-equal case once it has a proof, I could do either; the first is better given to a session that has not read D's proof file, which I have (§§0 to 7).

(Helm, 29 Dec: the second program for D's step from 54 nodes exists: `tools/meet/referee/work_deg3_onB/stepB.cpp`, written from the text by
the last referee of Statement D, 306 pairs, 0 open. The proof file's line that said one program was older than that report; corrected.)
Its correction, sent after: I overstated two things. README says sections 43.5, 43.8, 43.9 and 43.10 lean on Statement D; I found no such mention in 43.6 or 43.7, so "43.4 to 43.9" was wrong. D's proof file (§7) says every size already has at least two separate programs (54 to 74 nodes: also the writer's base run; from 75 on: also the writer's and referee A's step). Only the step "n ≥ 54" as a single statement has one program. So a second program there would be extra assurance, not a missing check. The verdict on 43.10 is unaffected.
