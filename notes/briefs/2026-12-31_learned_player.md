# Brief: a learned player for the longest-first building game (launch after the reset, 31 Dec 07:00 UTC)

The author's question, 30 Dec: "can we combine learning/model weight post-analysis with the game on larger and larger trees?" Model: the default worker (training small models and scans; no proof asked).

**Missing step it serves** (`notes/target.md`): a move rule or a safe-position test for the longest-first game that can be said for every size.
**Before starting:** `src/compress/MICRO.md` (small models; the dead-position test caught 86 to 89 percent, no short note was exact), the last two sections of `notes/star_cutting_board.md`, `src/rulebook/disc.cpp`.

1. Data: won and lost positions from the exact solver, 10 to 16 nodes. The player sees only the game's note, never the finished labelling. Positions described relative to size: run lengths, distances of waiting nodes from run ends, notes on their branches.
2. Train at every size of model, from a formula and a few questions up to as large as the machine trains in an hour or two (the author, 30 Dec: "why keep the model tiny? if it's complex let it be (the monster)").
   Size of the model is not a fault. What counts: does it hold on held-out sizes (train to 16, test on 17 to 19), and does the model needed grow with the tree? Plot accuracy against model size for each tree size.
3. Play 25, 30, 40, 60 nodes, on random and on awkward trees (`awkward.py`). Report wins without taking moves back, and with a small look-ahead. A lost play is the model's loss, not the game's.
4. From the best model, however large: which quantities decide, and can its play be written as a finite table or list of cases that does not mention n (any length)? Test that list exactly to 19. If a small model does as well, prefer it.
**Ends** if accuracy on held-out sizes falls with each size, or if wins at 40 need look-ahead that grows with the tree.
**Guess (helm):** plays well to about 30 to 40, breaks on equal stars, and leans on the distance from the ends of the runs.
