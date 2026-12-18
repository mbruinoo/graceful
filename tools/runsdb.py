#!/usr/bin/env python3
"""Build a queryable database of every search attempt from the result files in this repo.

    python3 tools/runsdb.py            # rebuilds runs.db (not committed; it is derived)
    python3 tools/runsdb.py "select ..."   # rebuild, then run one query and print the rows

Table runs: one row per attempt.
  source   file the row came from
  tree     tag of the tree in that file
  n        number of vertices
  zero     vertex holding label 0
  kind     kind of that vertex when the tag records it: leaf / lnb (has a leaf neighbour) / bridge / deep3
  moves    steps allowed (L one leaf, D two leaves, P pendant pair, T three leaves; R, C = three-step searcher modes)
  outcome  built / exhausted (no build exists) / cap (time limit, undecided)
  seconds, tried (positions tried), restarts, furthest (edges placed at the deepest point), extra (rest of the line)
"""
import sqlite3, glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "runs.db")
PATS = ["src/attack2/explore/zerobuild/out/*.out", "src/attack2/explore/zerolive/*.out", "src/attack2/explore/h5search/*.out"]
line = re.compile(r"^(\S+) (\d+) (\d+) (\S+) (built|exhausted|cap) ([\d.]+) (\d+) (\d+) (\d+)(.*)$")
if os.path.exists(DB): os.remove(DB)
db = sqlite3.connect(DB)
db.execute("create table runs(source,tree,n int,zero int,kind,moves,outcome,seconds real,tried int,restarts int,furthest int,extra)")
rows = 0
for pat in PATS:
    for f in sorted(glob.glob(os.path.join(ROOT, pat))):
        src = os.path.relpath(f, ROOT)
        if src.endswith("rerun75.out") or src.endswith("rerun75_part2.out"): continue   # superseded copies
        for l in open(f, errors="replace"):
            m = line.match(l.rstrip("\n"))
            if not m: continue
            tag = m.group(1); k = re.search(r"_(leaf|lnb|bridge|deep3)$", tag)
            db.execute("insert into runs values(?,?,?,?,?,?,?,?,?,?,?,?)", (src, tag, int(m.group(2)), int(m.group(3)), k.group(1) if k else None,
                       m.group(4), m.group(5), float(m.group(6)), int(m.group(7)), int(m.group(8)), int(m.group(9)), m.group(10).strip()))
            rows += 1
db.execute("create index i1 on runs(n,moves,outcome)"); db.commit()
print("%d attempts loaded into %s" % (rows, os.path.relpath(DB, ROOT)), file=sys.stderr)
if len(sys.argv) > 1:
    cur = db.execute(sys.argv[1]); print("\t".join(d[0] for d in cur.description))
    for r in cur: print("\t".join(str(x) for x in r))
