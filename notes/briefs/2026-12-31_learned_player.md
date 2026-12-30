# Brief: a learned player for the longest-first building game (launch after the reset, 31 Dec 07:00 UTC)

The author's question, 30 Dec: "can we combine learning/model weight post-analysis with the game on larger and larger trees?" Model: the default worker (training small models and scans; no proof asked).

**Missing step it serves** (`notes/target.md`): a move rule or a safe-position test for the longest-first game that can be said for every size.
**Before starting:** `src/compress/MICRO.md` (small models; the dead-position test caught 86 to 89 percent, no short note was exact), the last two sections of `notes/star_cutting_board.md`, `src/rulebook/disc.cpp`.

1. Data: won and lost positions from the exact solver, 10 to 16 nodes. The player sees only the game's note, never the finished labelling. Positions described relative to size: run lengths, distances of waiting nodes from run ends, notes on their branches.
2. Train very small models (a formula, a tree of a few questions, a net of a few dozen weights). Hold out whole sizes: train to 16, test on 17 to 19.
3. Play 25, 30, 40, 60 nodes, on random and on awkward trees (`awkward.py`). Report wins without taking moves back, and with a small look-ahead. A lost play is the model's loss, not the game's.
4. Read the weights: which few quantities decide? Write the candidate safe-position rule in one sentence and test it exactly to 19.
**Ends** if accuracy on held-out sizes falls with each size, or if wins at 40 need look-ahead that grows with the tree.
**Guess (helm):** plays well to about 30 to 40, breaks on equal stars, and leans on the distance from the ends of the runs.
