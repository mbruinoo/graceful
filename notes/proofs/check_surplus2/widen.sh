#!/bin/sh
# Reader B's Theorem U programs with the class widened to surplus <= 2, into gen/ (used only below 65 nodes for sums; see CLAUDE.md, MASK.md).
S=../check_wide; mkdir -p gen bin big
sed 's/if(best<=1)return true;/if(best<=2)return true;/' $S/wide.h > gen/wide.h
sed 's/if(best<=1)return true;/if(best<=2)return true;/' $S/sweep.cpp > gen/sweep.cpp
for f in wide.h sweep.cpp; do cmp -s $S/$f gen/$f && { echo "$f: class not changed"; exit 1; }; done
# sums are kept in 64 bits there: refuse trees above 64 nodes in the search
sed -i 's/int run(const Tree&t,int v,int tt,int fw,int lw,long bud,int tries){T=&t;/&if(t.n>64)abort();/' gen/wide.h; grep -q 't.n>64' gen/wide.h || { echo "guard missing"; exit 1; }
cp $S/base.cpp $S/dem.cpp gen/
for p in base dem sweep; do g++ -O3 -march=native -std=c++17 -fopenmp -o bin/$p gen/$p.cpp || exit 1; done
