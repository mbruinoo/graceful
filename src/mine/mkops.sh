#!/bin/bash
# mkops.sh: the search binaries of bench.sh.  ./op = src/opening/op.cpp as it is; out/op_qs = its Q bonus given to "Q or its turned-over twin"; out/op_bur = score minus QW x (deepest branch missing below a buried dot)
cd "$(dirname "$0")"; mkdir -p out; I="-I../opening -I../bigbuild"; g++ -O2 -w $I -o op ../opening/op.cpp
for k in qs bur; do patch -s -o out/op_$k.cpp ../opening/op.cpp op_$k.patch && g++ -O2 -w $I -o out/op_$k out/op_$k.cpp; done
