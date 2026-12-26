#!/bin/sh
# Every row of section 6 of aprime26_25dec.md. TOP=42 (default) stops the plain listing early; TOP=57 is the full base.
B=${B:-/tmp/rb}; TOP=${TOP:-42}; mkdir -p $B; for p in enum bridge tails kinds excluded agree follow spot; do g++ -O3 -march=native -std=c++17 -fopenmp -o $B/$p $p.cpp || exit 1; done
export THR=39:6,40:6,43:7,44:7 WIDE=6
$B/enum 28 48 $TOP 38 $B/T28      # every word, 13 to TOP nodes; writes the tables to 28 nodes (2 minutes) if they are not there
$B/bridge 28 $B/T28 58 107        # section 6.2, and on to 107
$B/tails 24; $B/kinds 27 84; $B/agree $B/T28 2 14; $B/excluded 14 24
$B/follow few 85 87; $B/follow mid 85 89; $B/follow ends 85 88; $B/follow rnd 1500 85 200 2; $B/follow rnd 500 200 600 3   # the text of section 5, literally
$B/follow rnd 300 85 600 1; $B/follow rnd 1200 85 600 11; $B/follow build 40 85 110 1; $B/follow midbuild 85 85; $B/follow build 600 85 200 7; $B/spot 6000 43 84 1; $B/spot 8000 58 84 5   # labellings built and tested
