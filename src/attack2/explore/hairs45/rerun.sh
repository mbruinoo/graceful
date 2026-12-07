#!/bin/bash
# re-run open cases of the threshold scan with 4 workers
for c in "4 4 22" "4 5 21" "4 5 23" "5 3 20" "5 3 21" "6 2 14" "5 4 19" "5 4 20" "5 4 21" "5 4 22" "5 4 23"; do
  timeout 700 python3 cpsat.py $c 600
done
