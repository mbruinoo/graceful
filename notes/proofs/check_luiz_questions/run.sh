#!/bin/sh
# Reader B's check for ../luiz_questions_27dec.md
set -e; cd "$(dirname "$0")"; D=$(mktemp -d); g++ -O2 -std=c++17 -o $D/classify classify.cpp
$D/classify 15 47 4 >$D/a & $D/classify 16 7 16 >$D/b & $D/classify 17 7 17 >$D/c & $D/classify 18 7 18 >$D/d & wait
cat $D/a; tail -n 2 $D/b; tail -n 2 $D/c; tail -n 2 $D/d; rm -r $D
