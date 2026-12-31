#!/bin/bash
# Scratch copy of exact.cpp with one added dump of (tree as given, numbers found); nothing else changed. Then check.py.
T=${1:-/tmp}; H="$(cd "$(dirname "$0")"; pwd)"
sed 's|^ // independent check from the definition| {FILE*f=fopen(getenv("DUMP"),"w");fprintf(f,"%lld %lld %d %d %lld %lld\\n",n,m,u,v,al,be);for(int i=0;i<m;i++)fprintf(f,"%d ",(int)isq[i]);fputs("\\n",f);for(int i=0;i<m;i++)fprintf(f,"%d ",lab[i]);fputs("\\n",f);for(int i=0;i<m;i++)for(int y:g[i])if(y<i)fprintf(f,"%d %d ",i,y);fputs("\\n",f);for(ll y=0;y<=N;y++)fprintf(f,"%d ",owner[y]);fputs("\\n",f);fclose(f);}\n&|' $H/../../../../src/blurred/exact.cpp > $T/dump.cpp
g++ -O2 -std=c++17 -o $T/dump $T/dump.cpp
run(){ DUMP=$T/d.$1.$7 timeout 170 $T/dump "$@"; python3 $H/check.py $T/d.$1.$7; rm -f $T/d.$1.$7; }
run rec 1000000 .25 .1 .015 .1 3 > $T/o1 & run path2 1000000 .25 .1 .03 .1 3 > $T/o2 & run rec 1000001 .25 .1 .015 .1 8 > $T/o3 & wait; cat $T/o1 $T/o2 $T/o3
