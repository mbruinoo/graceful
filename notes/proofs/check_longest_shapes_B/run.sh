#!/bin/sh
# Reader B's check: one thread, needs only g++. Exit 0 = passed.
set -e
here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
g++ -O2 -std=c++17 -o "$tmp/check" "$here/check.cpp"
"$tmp/check"
echo "--- control: wrong rules, must fail"
if "$tmp/check" wrong > "$tmp/ctl"; then echo "CONTROL DID NOT FAIL"; exit 1; fi
grep -E 'MISMATCH|mismatches' "$tmp/ctl"
echo PASSED
