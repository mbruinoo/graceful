# Scratch store

A Postgres table that keeps the scratch paper of the searches, so later work can look for patterns in it without
recomputing. Service code: [`index.ts`](index.ts) (Railway project `progress-relay`, service `scratch`, beside a
`Postgres` service). Client: [`scratch.py`](scratch.py). The address is not in the repo (set `SCRATCH_URL`); sessions hold no key, the
environment's network proxy adds it to each request.

Nothing here is evidence by itself: a number quoted in the README still has to come from a command in the repo.
Every saved row carries `run`, the folder and command that made it.

## Shared kinds

| kind | one row is | `data` holds |
|---|---|---|
| `chain` | one complete build of a tree | `class` (T, N, B, A), `moves` (list of moves in order, each with gap, parent slot, kind of move), `line` (final line as edges on slots) |
| `dead` | a line where the build got stuck | `line`, `waiting` (what still had to go in), `class`, `reason` if known |
| `kill` | a candidate rule and what killed it | `rule` (one sentence), `counterexample` (tree and line), `class`, `checked_to` |
| `line` | a line of interest that is not a full chain | `line`, `why` |
| `stat` | a count from a run | `what`, `value`, `command` |
| `opening` | one opening (start line) with its exact verdict | `class`, `size`, `line`, `live`, `Q` (largest demand on an end dot), `sample` |
| `opening_summary` | one tree's exact opening table, condensed | `class`, `by_size`: live/dead counts split by Q |
| `mreach` | the lines reachable under a chain rule for one tree (may be split in `part`s) | `class`, `rule`, `lines` ("size:live:line;..."), `part`, `parts` |

New kinds are fine; add a row to this table when one is introduced.
