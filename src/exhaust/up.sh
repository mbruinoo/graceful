#!/bin/bash
# up.sh : send finished sizes that are not yet in the scratch store (kind exhaust).  Needs SCRATCH_URL.
cd "$(dirname "$0")"; touch out/sent; python3 table.py json | sed 's/"tree": null, //' > out/up.jsonl; grep -vxFf out/sent out/up.jsonl > out/new.jsonl || exit 0
python3 ../../tools/scratch/scratch.py save "src/exhaust: run.sh, table.py json" --file out/new.jsonl && cat out/new.jsonl >> out/sent
