#!/bin/sh
# usage: run.sh BUILDDIR   (one thread)
set -e
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$1"
g++ -O2 -std=c++17 "$here/check.cpp" -o "$1/check_holes_B"
"$1/check_holes_B"
