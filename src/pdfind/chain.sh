#!/bin/bash
# chain.sh: the long runs of WRITEUP §3, §4 one after the other
while pgrep -x rounds.sh >/dev/null; do sleep 2; done
for f in 19.4 19.3 20.5; do ./rounds.sh out/h$f 1 10 60 > out/h$f.log 2>&1; done
for n in 70 100; do ./rounds.sh out/e$n 5 30 > out/e$n.log 2>&1; done
