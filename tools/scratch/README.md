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
| `blob` | a bulk file in the bucket | `name`, `format`, `fields`, `rows`, `command` |
| `stat` | a count from a run | `what`, `value`, `command` |
| `step` | one attempt to add a first leaf y on a bare dot w of a universal line (or, with `move` = any, a (T, v, y) with no universal step) | `case` (A: w was a leaf, B: inner), `move` (single, spare), `spares`, `smaller`, `larger` (null if w takes no leaf), `universal`, slots `v`, `u`, `w`, `y`, `spare`, `over_y` and `over_spare` (brackets over the gaps), `length`, `lost_single_peels` |
| `opening` | one opening (start line) with its exact verdict | `class`, `size`, `line`, `live`, `Q` (largest demand on an end dot), `sample` |
| `opening_summary` | one tree's exact opening table, condensed | `class`, `by_size`: live/dead counts split by Q |
| `mreach` | the lines reachable under a chain rule for one tree (may be split in `part`s) | `class`, `rule`, `lines` ("size:live:line;..."), `part`, `parts` |
| `piece` | one piece taken out of the universal lines of one rooted tree (`src/pieces`) | `d` (moves back to the nearest smaller universal line), `marked` (tree, [ ] = the piece's dot or leaf), `piece` (leaf, star, branch, layer), `size`, `best` (none, graceful, buildable, universal), `universal_lines`, `of_them_good`, `larger`, `smaller` |
| `exhaust` | one finished size of an exhaustive check (`src/exhaust`) | `what` (zero3: v of degree 3 or more on 0; zero2: degree 2; R; W3), `complete`, `trees`, `A` `B` `X` (rows of R by kind), `no_line`, `left` (the trees with no line), `steps` |
| `universal` | one tree that has killed several rules; test any new rule on these first (`src/mine/kill.sh`) | `name`, `use` |

New kinds are fine; add a row to this table when one is introduced.

## Bulk files

Full raw runs that are too large for rows (millions of lines) go to a storage bucket (`bulk`, same project) through
the same service: `scratch.py put FILE NAME RUN` and `scratch.py get NAME OUTFILE`. Compress first (`zstd` or `gzip`),
one record per line inside. Files are stored in 32 MB parts; the table `scratch_blob` (name, part, bytes, t, run)
lists them. After a put, save one row of kind `blob` with `data` = `{name, format, fields, rows, command}` so the
file can be found and read later. Limits: 150 GB in total for bulk files, 3 GB for the database.
