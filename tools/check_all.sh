#!/usr/bin/env bash
# One command for the computer checks behind notes/note_placement/note.md and README §42 to §44.
#   tools/check_all.sh quick            reduced sizes where a check is long; under 10 minutes on 4 cores
#   tools/check_all.sh full             every check at the size the note and the proof files quote; many hours
#   tools/check_all.sh full ID ID ...   only these checks (tools/check_all.sh list shows the IDs)
# Environment: SCRATCH_DIR  absolute path of a folder holding the deposited files (notes/note_placement/DEPOSIT.md), or
#              SCRATCH_URL  the private store; CHECK_WORK  work folder (default /tmp/graceful_check_all).
# Needs bash, g++, python3; Theorem 3 also numpy scipy highspy python-flint gmpy2.
# Every check runs in a fresh copy of the repository's notes/, src/ and tools/ with all committed out/ folders
# removed, so that nothing is skipped because a result is already there. A check passes only if its command ends
# well, every quoted line or count is printed, and no forbidden line is. Exit status: 0 all passed, 1 a check
# failed, 2 none failed but one could not be run.
set -u
export LC_ALL=C
{   # parsed whole before it runs, so that editing this file cannot disturb a running check
MODE=${1:-}; [ $# -gt 0 ] && shift
case "$MODE" in quick|full|list) ;; *) sed -n 2,9p "$0"; exit 64 ;; esac
ONLY=" $* "
ROOT=$(cd "$(dirname "$0")/.." && pwd)
W=${CHECK_WORK:-/tmp/graceful_check_all}
R=$W/repo; B=$W/bin; L=$W/log
NPASS=0; NFAIL=0; NSKIP=0; SUMMARY=()
if [ "$MODE" != list ]; then
  rm -rf "$R" "$B" "$L"; mkdir -p "$R" "$B" "$L"
  cp -r "$ROOT/notes" "$ROOT/src" "$ROOT/tools" "$R/"
  rm -rf "$R"/notes/proofs/check_*/out "$R"/notes/proofs/check_*/bin "$R"/tools/meet/referee/surplus2_A/out "$R"/src/catpos/out
  if [ -n "${SCRATCH_DIR:-}" ]; then
    case "$SCRATCH_DIR" in /*) export SCRATCH_DIR ;; *) echo "SCRATCH_DIR must be an absolute path"; exit 64 ;; esac
    if command -v sha256sum >/dev/null; then
      (cd "$SCRATCH_DIR" && sha256sum --ignore-missing -c "$ROOT/notes/note_placement/DEPOSIT.sha256") \
        || { echo "FAIL: a file in SCRATCH_DIR differs from notes/note_placement/DEPOSIT.sha256"; exit 1; }
    fi
  fi
fi
CXX17="g++ -O3 -march=native -std=c++17 -fopenmp"

# check ID "theorem" NEEDS "command" want...
#   NEEDS: - none, store (deposited files), py (the packages of Theorem 3)
#   want:  "text"  an extended regular expression some line must match
#          "=N:re" exactly N lines match    "!re" no line may match
check() {
  local id=$1 label=$2 needs=$3 cmd=$4; shift 4
  if [ "$MODE" = list ]; then printf '%-14s %s\n' "$id" "$label"; return; fi
  [ "$ONLY" != "  " ] && case "$ONLY" in *" $id "*) ;; *) return ;; esac
  if [ "$needs" = store ] && [ -z "${SCRATCH_DIR:-}${SCRATCH_URL:-}" ]; then
    skip "$id" "$label" "needs SCRATCH_DIR or SCRATCH_URL"; return; fi
  if [ "$needs" = py ] && ! python3 -c 'import numpy,scipy,highspy,flint,gmpy2' 2>/dev/null; then
    skip "$id" "$label" "needs python packages numpy scipy highspy python-flint gmpy2"; return; fi
  echo "=== $id: $label"
  local t0=$SECONDS rc bad=0 w n
  (cd "$R" && bash -e -o pipefail -c "$cmd") > "$L/$id.log" 2>&1; rc=$?
  [ $rc -ne 0 ] && { echo "  command ended with status $rc"; bad=1; }
  for w in "$@"; do
    case "$w" in
      "!"*) if grep -Eq -- "${w#!}" "$L/$id.log"; then echo "  FORBIDDEN line: $(grep -Em1 -- "${w#!}" "$L/$id.log")"; bad=1; fi ;;
      "="*) n=${w#=}; n=${n%%:*}; local got; got=$(grep -Ec -- "${w#*:}" "$L/$id.log")
            if [ "$got" = "$n" ]; then echo "  ok: $n lines match '${w#*:}'"; else echo "  DIFFERENT: '${w#*:}' matches $got lines, expected $n"; bad=1; fi ;;
      *)    if grep -Eq -- "$w" "$L/$id.log"; then echo "  ok: $(grep -Em1 -- "$w" "$L/$id.log" | sed 's/^ *//' | cut -c1-200)"
            else echo "  MISSING: '$w'"; bad=1; fi ;;
    esac
  done
  local dt=$((SECONDS - t0))
  if [ $bad = 0 ]; then NPASS=$((NPASS+1)); SUMMARY+=("passed  ${dt}s  $id  $label"); echo "  PASSED (${dt}s)"
  else NFAIL=$((NFAIL+1)); SUMMARY+=("FAILED  ${dt}s  $id  $label"); echo "  ######## FAILED: $id (log: $L/$id.log) ########"; fi
}
skip() { [ "$MODE" = list ] && return; NSKIP=$((NSKIP+1)); SUMMARY+=("not run      $1  $2 ($3)"); echo "=== $1: NOT RUN: $3"; }
quick() { [ "$MODE" = quick ] || [ "$MODE" = list ]; }
full()  { [ "$MODE" = full ]  || [ "$MODE" = list ]; }
# sum of the field that follows word $1 on the lines matching $2, printed as "SUM <tag> <total>"
export SUMF='{for(i=1;i<NF;i++) if($i==k) s+=$(i+1)} END{printf "SUM %s %.0f\n", tag, s}'

# ---------------------------------------------------------------- Theorem 1, Theorem 6
check luiz "Corollaries 1.1 and 1.2 (Luiz 7.2, 7.3, perfect matchings)" - \
  "sh notes/proofs/check_luiz_questions/run.sh" \
  "^6 47 66 1 yes" "=6:^[1-6] [0-9]+ [0-9]+ 1 yes" \
  "^15 \| 1132 \| 824 \| 1 \| 594/0 \| 20/0 \| 276/0 " "^16 \| 2410 \| 1595 \| 0 \| 1092/0 \| 40/0 \| 586/0 " \
  "^17 \| 5098 \| 3035 \| 0 \| 1990/0 \| 69/0 \| 1201/0 " "^18 \| 11020 \| 5862 \| 0 \| 3661/0 \| 127/0 \| 2488/0 " \
  "exceptions of 43.3 at these sizes: 7, found without a labelling: 7, sets equal" \
  "=4:found without a labelling: [0-9]+, sets equal" "!sets differ"

check t5 "Theorem 1: subcubic lobsters with an alpha-labelling" - \
  "cd notes/proofs/check_subcubic_lobster_alpha && python3 check.py && python3 five.py" \
  "1\. 1031 rows .* and 13 whole labellings: all right" "2\. 19619 states" "all checks passed" \
  "0PL: 8 nodes, .* 0 can be completed" "0PCL: 12 nodes, .* 0 can be completed" "=5:: [0-9]+ nodes, .* 0 can be completed"
check t6 "Theorem 6 and §6 (tests of the hand proof)" - \
  "sh notes/proofs/check_new_trees/run.sh $B/new" \
  "=14:nothing wrong, nothing missing" "words of 19 nodes: 22211" "words of 20 nodes: 38529" "cat 20 nodes: 1632 words" "lob 22 nodes: 115940 words" \
  "!FAILED" "!Traceback"

# ---------------------------------------------------------------- Theorem 4
check t3a "Theorem 4, letters 012" store \
  "sh notes/proofs/check_lobster_anyletters/run.sh $B/any" \
  "19 to 25 nodes: 83466258 pairs asked, 1424 excluded, none open" "259 at 19..46 nodes" \
  "n >= 38: 276 pairs of places, 1096214 branches closed, 0 left open" "^ALL SHOWN \(0 open\)"
quick && check t3b "Theorem 4, letters 0123: step and base 41 to 42 (reduced)" store \
  "sh notes/proofs/check_lobster_deg3/run.sh $B/deg3 >/dev/null 2>&1 & p=\$!; while [ ! -x $B/deg3/lone ] || [ ! -f $B/deg3/LABELS ]; do sleep 1; kill -0 \$p; done; sleep 1; pkill -P \$p; kill \$p 2>/dev/null; wait \$p || true
   $B/deg3/check $B/deg3/CERT $B/deg3/LABELS step 54; $B/deg3/check $B/deg3/CERT $B/deg3/LABELS base 41 42; $B/deg3/lone" \
  "step for n >= 54: 286 pairs of places, 215348272 readings, .* not closed 0" "=2:^0 open" \
  "=3:IMPOSSIBLE," "27 pairs searched, 29 excluded" "66 pairs searched, 0 excluded"
full && check t3b "Theorem 4, letters 0123: step, base 41 to 53, exceptions, tests" store \
  "TESTS=1 sh notes/proofs/check_lobster_deg3/run.sh $B/deg3" \
  "step for n >= 54: 286 pairs of places, 215348272 readings, .* not closed 0" "=5:^0 open" \
  "=3:IMPOSSIBLE," "27 pairs searched, 29 excluded" "66 pairs searched, 0 excluded" \
  "92596 pairs, 540 excluded, 0 of them met" "51876 cases, 12635 excluded" "861802 normal pairs, 1514 excluded" \
  "not closed 49 " "535314 spoiled blocks, 535314 refused, 0 accepted"
full && check t3b-onB "Theorem 4, letters 0123: referee's programs on reader B's text (step, base 44 to 53, whole labellings)" store \
  "sh tools/meet/referee/work_deg3_onB/run.sh $B/onB" "labels 622290 bad 0" "^step 54: jobs 306 .* jobs open 0" "=10:^base [0-9]+: jobs " \
  "^3131313 \(2,4\): .* with a labelling 0," "^3131313 \(3,5\): .* with a labelling 0," "^\(2,3\): .* with a labelling 0, capped 0" "!Traceback"
full && check t3a-make "Theorem 4, letters 012: the two lists made anew, then the check and its tests" - \
  "MAKE=1 TESTS=1 sh notes/proofs/check_lobster_anyletters/run.sh $B/anymake" \
  "n >= 38: 276 pairs of places, .* 0 left open" "^ALL SHOWN \(0 open\)"

# ---------------------------------------------------------------- long tails, Theorem 5
check tails "Long tails (§5.2)" store \
  "sh notes/proofs/check_lobster_tails/run.sh $B/tails | tee $B/tails.out
   awk -v k=pairs -v tag=strip '/q - p >= 14/{sub(/^n=[0-9]+ /,\"\")} /q - p >= 14/{s+=\$2} END{printf \"SUM strip %.0f\n\",s}' $B/tails.out" \
  "sum: pairs 119552, excluded 448, reached 119549, not reached 3" "sum: pairs 209240, excluded 784, reached 201174, not reached 8066" \
  "lines 764730, not a labelling 0, twice 0; needed 764730 .* missing 0" "sum: pairs 258469 without a cut 0 steps 681334 false 0" \
  "SUM strip 427401"
check t4 "Theorem 5 (23 and 17 places)" store \
  "sh notes/proofs/check_lobster_middle_low/run.sh $B/low" \
  "251039 labellings right" "774 possible, 774 in the file, 2366 layouts right" "4474 needed, 4474 in the file, 14560 layouts right" \
  "130 layouts right" "distance 17, both ends on one side" "Distance tested, ends on opposite sides: 23" "^ALL SHOWN \(0 failures\)"
check t4-early "Theorem 5, earlier form (1,000 places)" store \
  "sh notes/proofs/check_lobster_middle/run.sh $B/mid" "408706 layouts right" "^ALL SHOWN \(0 failures\)"
full && check t4-make "Theorem 5 (23 places): its files made anew, then the check" store \
  "MAKE=1 sh notes/proofs/check_lobster_middle_low/run.sh $B/lowmake" "^ALL SHOWN \(0 failures\)"
full && check t4-early-make "Theorem 5, earlier form: end tables made anew, check, whole labellings" store \
  "MAKE=1 TESTS=1 sh notes/proofs/check_lobster_middle/run.sh $B/midmake" "^ALL SHOWN \(0 failures\)"
full && check tails-make "Long tails: the file of small labellings made anew" store \
  "MAKE=1 sh notes/proofs/check_lobster_tails/run.sh $B/tailsmake" \
  "lines 764730, not a labelling 0, twice 0; needed 764730 .* missing 0"

# ---------------------------------------------------------------- Theorem 2
FOLLOW="cd notes/proofs/check_surplus2 && mkdir -p bin && g++ -O2 -std=c++17 -fopenmp -o bin/follow follow.cpp"
quick && check t1-follow "Theorem 2: the hand text followed, 65 to 97 vertices; 1,000 built (reduced)" - \
  "$FOLLOW && NEAR=1 bin/follow cuts 400000 12 65 97 v && NEAR=1 bin/follow build 1000 21 98 300" \
  "words 400000 pairs 8628798 .* failures 0," "built and tested 4000 not built 0 failures 0"
full && check t1-follow "Theorem 2: the hand text followed and built (proof file §11)" - \
  "$FOLLOW && NEAR=1 bin/follow cuts 1000000 11 98 300 v && NEAR=1 bin/follow cuts 400000 12 65 97 v
   NEAR=1 bin/follow build 5000 21 98 300 && bin/follow build 4000 22 98 300 && bin/follow build 8000 23 31 97
   DUMP=1 NEAR=1 bin/follow build 1000 7 98 300 | python3 test_labels.py
   SUR=3 NEAR=1 bin/follow cuts 5000 3 98 300 > control.txt 2>&1 || true; grep -Eiq 'fail|abort|false|miss' control.txt && echo 'CONTROL stops as it should'" \
  "words 1000000 pairs 21573721 .* failures 0," "words 400000 pairs 8628798 .* failures 0," \
  "demands 19999 built and tested 19999 not built 0 failures 0" "demands 15996 built and tested 15996 not built 0 failures 0" \
  "demands 32000 built and tested 32000 not built 0 failures 0" "4000 labellings right, 0 wrong" "CONTROL stops as it should"
quick && check t1-search "Theorem 2: every place by search alone, 16 to 18 (reduced)" - \
  "cd src/catpos && sh small2.sh 16 18" "=3:^n=1[678] .*otherwise missing 0, open 0" "n=17 .*parity exception 20,"
full && check t1-search "Theorem 2: every place by search alone, 16 to 31" - \
  "cd src/catpos && sh small2.sh 16 31" "=16:^n=[0-9]+ words .*otherwise missing 0, open 0"
full && check t1-refA "Theorem 2: base 16 to 97, referee A's programs (tables about 2 GB)" - \
  "W=$B/refA sh tools/meet/referee/surplus2_A/run.sh build; cd $B/refA; grep '^OPEN' dir.log | ./perm 900; cat dir.log dirrest.log" \
  "n=31 words 49020 .* OPEN [0-9]+" "still open 0" "n=40 words 1324452 .* OPEN 0" "^ALLDONE" "!FAILED" \
  "!^n=(3[2-9]|40) .* OPEN [1-9]" "!^(rest|pre) .* OPEN [1-9]" "!met although excluded: [1-9]" "=57:^(rest|pre) n=[0-9]+ "
full && check t1-readerB "Theorem 2: reader B's third set (14 to 31 by search, sweeps to 97)" - \
  "cd notes/proofs/check_surplus2 && sh widen.sh && ./run_all.sh; cat out/base.txt out/sweep.txt out/sweep_part.txt out/dem.txt" \
  "n=31 words 49020 demands 352180592 excluded 5460 .* unsettled 0" "!excluded-but-met [1-9]" "!open [1-9]"

# ---------------------------------------------------------------- Theorem A
AP26="cd notes/proofs/check_aprime26"
quick && check tA "Theorem A: end pieces, exclusions, hand text on a few words (reduced)" - \
  "$AP26 && for p in kinds excluded follow spot; do $CXX17 -o $B/a26_\$p \$p.cpp; done
   $B/a26_kinds 27 84; $B/a26_excluded 14 20; $B/a26_follow few 85 87; $B/a26_spot 600 43 84 1" \
  "allowed 1782, OPEN 0;.* allowed 7142, OPEN 0" "=7: nodes: excluded [0-9]+, met 0$" "43..84 nodes: random demands 1169, OPEN 0" "!OPEN [1-9]" "!wrong [1-9]"
full && check tA "Theorem A: every row of §6 of the proof file, base to 57" - \
  "$AP26 && TOP=57 B=$B/a26 sh run.sh" "!OPEN [1-9]" "!open [1-9]" "!wrong [1-9]" "!met [1-9]" \
  "allowed 1782, OPEN 0;.* allowed 7142, OPEN 0"

# ---------------------------------------------------------------- Theorem B (and the earlier A′)
quick && check tB "Theorem B and A′: search alone at 18 to 21, hand text read on a sample (reduced)" - \
  "cd notes/proofs/check_aprime && $CXX17 -o $B/direct direct.cpp && for n in 18 19 20 21; do $B/direct \$n 20000000 | tail -1; done; python3 recipe_ends.py 40" \
  "n 18 .* found 7740 .* open 0 bad 0" "n 19 .* found 12500 .* open 0 bad 0" "n 20 .* found 19990 .* open 0 bad 0" "n 21 .* found 31575 .* open 0 bad 0" \
  "demands 12685 no failure"
full && check tB "Theorem B and A′: run.sh (section 6 and 8 of the proof file)" - \
  "cd notes/proofs/check_aprime && sh run.sh $B/aprime | tee $B/aprime.out
   awk '/^n [0-9]+ words .* left after one cut/{ if(\$2>=28){a+=\$6; l+=\$13} } END{printf \"SUM kindA allowed %.0f left %.0f\n\",a,l}' $B/aprime.out
   awk -F'[= ]' '/^n=[0-9]+ part/{for(i=1;i<NF;i++) if(\$i==\"found\") s+=\$(i+1)} END{printf \"SUM tail_second %.0f\n\",s}' $B/aprime.out" \
  "n 24 .* found 122099 .* open 0 bad 0" "n 27 .* allowed 455582 .* open 0" "SUM kindA allowed 742732070 left 50527" "^64$" \
  "listed demands 13, labelled and tested 13, open 0" "SUM tail_second 3818662" "cuts of the hand proof carried out: 22631, built and right 22631, wrong 0" \
  "n 26 words 16169 places 212163 excluded 0 not in the tables 212163 open 0" "^81$" "!open [1-9]" "!wrong [1-9]" "!bad [1-9]"
full && check tB-second "Theorem B: second base, 18 to 94, referee A's nbase.cpp" - \
  "cd tools/meet/referee/base_A && mkdir -p out && $CXX17 -o out/tab tab.cpp && $CXX17 -o out/nbase nbase.cpp
   for n in \$(seq 1 16); do out/tab \$n 100000000 0; done; for n in \$(seq 17 25); do out/tab \$n 3000 2; done
   out/nbase tab 12 25 && MG=99 out/nbase walk 26 57 && out/nbase walk 58 94" \
  "^tab n=25 words=11032 pairs=139164 .* impossible=0 open=0" "^walk n=94 .* open=0$" "tab 12\.\.25 done: open or impossible 2," \
  "walk 26\.\.57 done: open or impossible 0," "walk 58\.\.94 done: open or impossible 0,"

# ---------------------------------------------------------------- Theorem 3
INNER="cd notes/proofs/check_inner"
quick && check t2 "Theorem 3: size bounds and one range of certificates (reduced)" py \
  "$INNER && python3 bounds.py && python3 gen.py 2000 2200 14000 40 $B/2000.gz && python3 verify.py $B/2000.gz" \
  "t = 800 to 899: L at most 4865, n >= 13866 suffices" "t 2000 to 2200, n >= 14000: .* ALL CLOSED" "27 regions cover everything, 10606 leaves, all exact"
full && check t2 "Theorem 3: every computation of §8 that is reader B's (run.sh, LONG=1)" py \
  "$INNER && LONG=1 sh run.sh $B/inner | tee $B/inner.out
   awk '/regions cover everything/{for(i=1;i<NF;i++) if(\$(i+1)==\"leaves,\" && !(\$0 ~ /t >= 2000 and < 2200/ && seen++)) s+=\$i} END{printf \"SUM certificates %.0f\\n\",s}' $B/inner.out" \
  "18 letters: 96 surroundings, open A 0 B 0 D 0 E 0 F 0" "t = 48: .* CLOSED" "n >= 13866 suffices" "t >= 4000, n >= 14000: .* all exact" \
  "SUM certificates 210779" "bad 0$" " 0 wrong$" "92 pairs outside Theorem U2 .* 0 left over" "228 pairs outside Theorem U2 .* 0 left over" \
  "!Traceback" "!NOT CLOSED"

# ---------------------------------------------------------------- README §42: the earlier classes
quick && check s42-small "§42: overlap of the first two classes; perfect-matching lifts" - \
  "python3 src/catpos/overlap.py && python3 src/libcheck/pm_lift.py" "trees in both classes, .* largest 20" "lifts that are not graceful: 0"
full && check s42-small "§42: overlap of the first two classes; perfect-matching lifts" - \
  "python3 src/catpos/overlap.py && python3 src/libcheck/pm_lift.py" "trees in both classes, .* largest 20" "lifts that are not graceful: 0"
full && check s42-even "§42: evenly leafed words (catpos proof file §10)" - \
  "cd notes/proofs/check_catpos && $CXX17 -o $B/catB check.cpp && C=$B/catB
   \$C lemma1 7; \$C lemma2 14 2; \$C lemma3 1 2; \$C lemma3 2 1; \$C lemma2t 1 3 17 28; \$C lemma2t 2 3 21 23; \$C lemma2t 2 4 21 24
   DUMP=$B/d1.txt \$C base 1 4 17 33; DUMP=$B/d2.txt \$C base 2 5 21 33; python3 verify.py $B/d1.txt; python3 verify.py $B/d2.txt" \
  "=2:labellings right, 0 wrong" "!open [1-9]" "!Traceback"
full && check s42-sameside "§42: bare spine nodes on one side (proof file §10, about 2 h)" - \
  "cd notes/proofs/check_sameside && mkdir -p bin && for p in check sweep lemma2; do $CXX17 -o bin/\$p \$p.cpp; done
   bin/check lists 18; GOODOUT=bin/good.txt bin/check base 14 31; GOOD=bin/good.txt bin/check base 32 58
   for n in \$(seq 57 95); do bin/sweep \$n bin/good.txt; done
   bin/check base 31 31 bin/c31.txt; python3 verify.py bin/c31.txt 31; bin/lemma2 24 32; bin/lemma2 60 62 random 20000; bin/lemma2 100 160 random 1500" \
  "n=15 words .* missing 0" "!Traceback"
full && check s42-wide "§42: one side at most one ahead (proof file §10, about 4 h)" - \
  "cd notes/proofs/check_wide && mkdir -p bin big out && for p in base dem sweep places lem1 lemma2 lists; do $CXX17 -o bin/\$p \$p.cpp; done
   for n in \$(seq 14 32); do bin/base \$n > out/b\$n.txt; done; cat out/b1[4-9].txt out/b2?.txt out/b30.txt | grep ^BAD > big.bad
   python3 mkbad.py; sh ./run_cuts.sh; for n in \$(seq 14 30); do bin/places \$n; done
   bin/lemma2 14 20; bin/lemma2 21 22; bin/lemma2 44 60 random 1500; bin/lemma2 100 130 random 150
   bin/lem1 30 1500; bin/lem1 34 1000; bin/lem1 41 30; bin/lem1 46 60; python3 wordlist.py 16 | bin/lists | python3 verify.py lists out/b16.txt
   grep -h . out/b31.txt out/b32.txt out/sweep.txt out/dem.txt | grep -v ^BAD" \
  "n=31 words 19911 .* unsettled 0" "n=32 words 27470 .* unsettled 0" "n=84 pairs without a usable cut 0 " "!excluded-but-met [1-9]" "!Traceback"
full && check s31-allcat "§4 Observation: every caterpillar 16 to 31 (referee A's program)" - \
  "cd tools/meet/referee/allcat_A && $CXX17 -o $B/wit witness.cpp && for n in \$(seq 16 31); do $B/wit all \$n; done" \
  "=16:^all [0-9]+ trees .* failed-verify 0 .* open 0 " "^all 31 trees 416325 pairs 201272681 " "!Traceback"

# ---------------------------------------------------------------- README §43.6 to §43.10 (reader B's checks)
check s43-6a "§43.6 part 1: small table, row check and walk (about 2 min)" - \
  "sh src/lobster/deg4/small/check.sh" \
  "the words to 27 nodes left over are exactly reader B's 269: \(ii\) to \(iv\) apply unchanged" "!Traceback" "!wrong [1-9]"
full && check s43-6b "§43.6 part 2: nine letters, walk, words, controls (about 15 min, one core)" - \
  "sh tools/meet/referee/work_alpha4_2_B/run.sh" \
  "exceptions as committed" "controls \(refusals expected\)" "!Traceback"
check s43-7 "§43.7: eleven letters, rows, Machine Lemma A, 1,000 whole trees, control, Machine Lemma B (about 3 min)" - \
  "sh tools/meet/referee/work_three_steps_k_B/run.sh" \
  "^42113d2acfff6790428ef90f0c134d9e599cae7d0e18a9c142773091bd01d07b" \
  "^rows: 12770 B, 4840 T, 0 wrong$" "^walk: 404660 states kept, 404660 expanded, 0 refused, empty sets 0$" \
  "^whole trees: 1000 built \(23 to 1002 nodes, 51% of letters k\), 0 wrong, 0 not spelled$" \
  "^rows: 12770 B, 4840 T, 0 wrong \(control: k rows dropped\)$" "REFUSED kfke" \
  "^words 2370511, different trees 368386$" "^without a labelling: 7$" "!Traceback"
full && check s43-8 "§43.8: long arms, six seeds and the damage control (about 8 min, 4 cores)" - \
  "sh notes/proofs/check_long_arms_4_B/run.sh" \
  "^seed 11 shape 0: 400 trees right, junctions 1\.\.6, nodes 248\.\.6854, .*labeller failures 0$" \
  "^seed 12 shape 0: 200 trees right, junctions 1\.\.12, nodes 248\.\.32117, .*labeller failures 0$" \
  "^seed 13 shape 1: 100 trees right, junctions 1\.\.23, nodes 248\.\.79792, .*labeller failures 0$" \
  "^seed 14 shape 2: 200 trees right, junctions 1\.\.30, nodes 248\.\.6179, .*labeller failures 0$" \
  "^seed 15 shape 2: 40 trees right, junctions 25\.\.30, nodes 5007\.\.6294, .*labeller failures 0$" \
  "^seed 16 shape 0: 40 trees right, junctions 11\.\.30, nodes 4042\.\.99847, .*labeller failures 0$" \
  "^10 damaged labellings, all refused$" "!DAMAGE NOT NOTICED" "!FAILED" "!Traceback"
full && check s43-9 "§43.9: three long arms, reader B's piece lists and random trees (about an hour, 4 cores)" - \
  "sh notes/proofs/check_long_arms_B/run.sh" \
  "^small pieces right: 20$" "^side bound right on all words of 1 to 11 letters: 5592404$" \
  "^arms of 96 or more nodes meeting the condition, all long: 20000$" \
  "=7:piece search gave up: 0 " "!Traceback"
full && check s43-10a "§43.10: rough and whole labellings, heights 1 and 2, controls (about 15 min, 4 cores)" - \
  "sh notes/proofs/check_long_arms_8_B/run.sh $B/la8" \
  "=2:^rough seed=[12] control=None: 200 trees, .*failures 0; bound 8\^\(h\+1\)W-3W broken 0 times" \
  "^rough seed=3 control=onecolour: 24 trees, .*failures 2996;" "^rough seed=4 control=lopsided: 40 trees, .*broken 40 times" \
  "=2:^real H=1 seed=[12] control=None: 8 whole trees right \(largest [0-9]+ nodes\), 0 wrong," \
  "^real H=2 seed=5 control=None: 1 whole trees right \(largest 474742 nodes\), 0 wrong," \
  "^real H=1 seed=1 control=noD: 0 whole trees right \(largest 0 nodes\), 4 wrong," "!Traceback"
quick && check s43-10r "§43.10 second theorem: run2.sh rough part, reduced (a few minutes)" - \
  "D=$B/la82r sh notes/proofs/check_long_arms_8_B/run2.sh rough" \
  "=4:^rough2 seed=[1-4]: 120 trees .*, 0 failures of the rows; .*D: 0$" "!Traceback" "!FAILED"
full && check s43-10b "§43.10 second theorem: run2.sh, all parts (rough, controls, real; about 20 min)" - \
  "D=$B/la82 sh notes/proofs/check_long_arms_8_B/run2.sh" \
  "=4:^rough2 seed=[1-4]: 120 trees .*, 0 failures of the rows; .*D: 0$" \
  "places with no row 1495 of 7975; trees with such a place 40 of 40" \
  "places with no row 448 of [0-9]+; trees with such a place 40 of 40" \
  "places with no row 1046 of [0-9]+; trees with such a place 40 of 40" \
  "=3:^real2 H=1 seed=[1-3] noD=[A-Za-z]+: 8 whole trees right \(largest [0-9]+ nodes\), 0 wrong labellings" \
  "^real2 H=1 seed=1 noD=[A-Za-z]+: 1 whole trees right \(largest [0-9]+ nodes\), 3 wrong labellings" \
  "^real2 H=2 seed=2 noD=[A-Za-z]+: 1 whole trees right \(largest 240357 nodes\), 0 wrong labellings" "!Traceback"

full && check s43-short "§43.8, §43.9: short arms and exempt end junctions (about 20 min, 4 cores)" - \
  "sh notes/proofs/check_long_arms_short_B/run.sh" \
  "^table A: 608 starts, 0 words of 8 letters without a start" "^table B: 210 starts, 0 words of 6 letters without a start" \
  "=2:^mode 1 seed [12]: 600 labellings right," "^mode 2 seed 1: 608 labellings right," "^mode 2 seed 2: 610 labellings right," \
  "=2:^mode 3 seed [12]: 200 labellings right," "=2:^mode 4 seed [12]: 500 labellings right," \
  "^20 damaged labellings, all refused" "^mode 1 seed 7 BROKEN RULE: 17 of 40 refused" \
  "^mode 2 seed 7 BROKEN RULE: 40 of 40 refused" "^mode 4 seed 7 BROKEN RULE: 35 of 40 refused" "!Traceback"

full && check s43-10c "§43.10 third theorem: small trees and controls (about 20 min; run.sh ends 1 on its last control)" - \
  "rc=0; D=$B/la12 sh notes/proofs/check_long_arms_12_B/run.sh || rc=\$?; test \$rc = 1" \
  "=13:^whole trees: 4 right, 0 wrong" "=3:^whole trees: 0 right, 2 wrong" \
  "=3:^FAIL: row R3 named by the proof fails" "!Traceback"
full && check s43-10d "§43.10 third theorem: one tree at the theorem's sizes, 51M nodes (about 10 min, 1 GB)" - \
  "D=$B/la12big sh notes/proofs/check_long_arms_12_B/run.sh big" \
  "^tree: 51087213 nodes" "^whole trees: 2 right, 0 wrong" "!Traceback" "!^FAIL"

full && check s43-10e "§43.10 top junction: whole trees and controls (about 35 min, 4 cores)" - \
  "sh notes/proofs/check_top_junction_B/run.sh $B/tj" \
  "=23:control=None .*: right$" "=4:control=(nocolour|offbyone) .*: WRONG edge sums" \
  "=2:control=nohalf .* rejected: not halfway" "!Traceback"

full && check s43-10f "§43.10 lopsided junctions: rows at the theorem's sizes, six 300,000-node trees, controls (about 40 min, 4 cores)" - \
  "sh notes/proofs/check_long_arms_15_B/run.sh $B/la15" \
  "=2:96300 places built, 0 missed" "=1:two edges exchange boundaries: 200 of 200 rejected" \
  "=6:^real .*nodes: ok$" "=2:spoil=(colour|shift).*: labelling wrong" "^ALL PASSED" "!Traceback"

full && check s43-10g "§43.10 stacked lopsided junctions: rows, top node, whole trees, controls (about 20 min, 4 cores)" - \
  "sh notes/proofs/check_long_arms_16_B/run.sh $B/la16" \
  "300 trees up to height 8, 33125 places built and verified" "least share of good places on the smallest branch 0.999" \
  "=3:^control, .*: (39 of 39|69 of 69) failed, as required" "^whole tree top .*440381 nodes.*alpha-labelling$" \
  "=2:spoil=(colour|shift).*: labelling wrong" "^ALL PASSED" "!Traceback"

full && check s43-11 "§43.11: guests on a stretch, whole trees and controls (about 10 min, 4 cores)" - \
  "sh notes/proofs/check_guests_B/run.sh" \
  "^t1 seed 1: 400 trees right, 0 wrong" "^t2 seed 2: 400 trees right, 0 wrong" "^j seed 4: 200 trees right, 0 wrong" \
  "^j seed 5: 80 trees right, 0 wrong" "^lead1 seed 3: 400 trees right, 0 wrong" "^t1 seed 6: 40 trees right, 0 wrong" \
  "^j seed 7: 10 trees right, 0 wrong" "=7:DAMAGE=[123]: [0-9]+ damaged, [0-9]+ refused, 0 accepted" "!Traceback"

full && check s43-11t "§43.11: trees at the far end stretches (about 12 min, 4 cores)" - \
  "D=$B/tipsB sh notes/proofs/check_tips_B/run.sh" \
  "^lemma: 37935 triples .*all right" "at g = f - 5m there are 21 places" \
  "^shape 1 seed 1 .*16 right, 0 wrong" "^shape 1 seed 4 .*4 right, 0 wrong" "^shape 2 seed 2 .*8 right, 0 wrong" \
  "^shape top seed 3 .*12 right, 0 wrong" "=1:control 1: 0 right, 2 wrong" "=3:control [123]: 0 right, 4 wrong" \
  "^exit 0" "!Traceback"

[ "$MODE" = list ] && exit 0
echo; echo "================ $MODE: $NPASS passed, $NFAIL failed, $NSKIP not run; $((SECONDS/60)) min $((SECONDS%60)) s"
printf '%s\n' "${SUMMARY[@]}"
[ $NFAIL -gt 0 ] && { echo "######## $NFAIL CHECK(S) FAILED"; exit 1; }
[ $NSKIP -gt 0 ] && exit 2
exit 0
}
